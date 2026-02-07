import secrets
import base64
from datetime import datetime, timedelta
from typing import Any, Optional, List
from fastapi import APIRouter, Depends, HTTPException, Body, Request
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app import models, schemas
from app.api import deps
from app.core import security
from app.services.storage import storage
from app.services.encryption import EncryptionService
from app.services.audit import audit_service

router = APIRouter()

@router.post("/", response_model=schemas.LinkRead)
def create_link(
    request: Request,
    *,
    db: Session = Depends(deps.get_db),
    link_in: schemas.LinkCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
    _ = Depends(deps.RoleChecker(deps.Permission.CREATE_LINK))
) -> Any:
    # Check if file belongs to user
    file_record = db.query(models.File).filter(models.File.id == link_in.file_id).first()
    if not file_record:
        raise HTTPException(status_code=404, detail="File not found")
    if file_record.owner_id != current_user.id and not current_user.is_superuser:
        raise HTTPException(status_code=403, detail="Not enough permissions")
        
    # Create Link
    token = secrets.token_urlsafe(16)
    hashed_pwd = security.get_password_hash(link_in.password) if link_in.password else None
    expires_at = datetime.utcnow() + timedelta(minutes=link_in.expires_minutes) if link_in.expires_minutes else None
    
    link = models.Link(
        token=token,
        file_id=link_in.file_id,
        created_by_id=current_user.id,
        password_hash=hashed_pwd,
        expires_at=expires_at,
        max_clicks=link_in.max_clicks,
        is_active=True
    )
    db.add(link)
    db.commit()
    db.refresh(link)
    
    audit_service.log(
        db=db,
        action="CREATE_LINK",
        ip_address=request.client.host,
        user_id=current_user.id,
        resource_id=link.token,
        details=f"File ID: {link.file_id}"
    )
    
    return schemas.LinkRead(
        token=str(link.token), # explicit casting for safety
        expires_at=link.expires_at,
        max_clicks=link.max_clicks,
        is_protected=bool(link.password_hash)
    )

@router.post("/{token}/access", response_model=schemas.FileRead)
def access_link_info(
    token: str,
    password_in: schemas.LinkAccess = Body(...),
    db: Session = Depends(deps.get_db),
) -> Any:
    link = _get_valid_link(db, token)
    
    if link.password_hash:
        if not password_in.password:
            # Tell frontend password is required
            raise HTTPException(status_code=401, detail="Password required")
        if not security.verify_password(password_in.password, link.password_hash):
             raise HTTPException(status_code=401, detail="Incorrect password")
             
    # Don't increment click count just for viewing info? 
    # Usually "Burn on Read" means burn on DOWNLOAD.
    # So we return file info here.
    return link.file

@router.post("/{token}/download")
def download_link(
    token: str,
    request: Request,
    password_in: schemas.LinkAccess = Body(None), # Optional body
    db: Session = Depends(deps.get_db),
):
    link = _get_valid_link(db, token)
    
    # Audit Log (Attempt)
    # We log logic hits? Or success only?
    # Log attempt here if password fails?
    # Let's log Success for now to avoid spam.
    
    # Password Check
    if link.password_hash:
        pwd = password_in.password if password_in else None
        if not pwd:
            raise HTTPException(status_code=401, detail="Password required")
        if not security.verify_password(pwd, link.password_hash):
            raise HTTPException(status_code=401, detail="Incorrect password")
    
    # Check Logic
    if link.max_clicks is not None and link.click_count >= link.max_clicks:
        raise HTTPException(status_code=410, detail="Link has been used up")
        
    # Increment Click
    link.click_count += 1
    db.commit()
    
    audit_service.log(
        db=db,
        action="DOWNLOAD_LINK",
        ip_address=request.client.host,
        user_id=None, # Anonymous or public
        resource_id=token,
        details=f"File ID: {link.file_id}"
    )
    
    file_record = link.file
    
    # Decrypt Logic (Duplicated from files.py, could refactor)
    try:
        encrypted_stream = storage.get_file_stream(file_record.storage_path)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="File content not found")
        
    key = base64.b64decode(file_record.encryption_key_id)
    service = EncryptionService(key)
    decrypted_generator = service.decrypt_stream(encrypted_stream, file_size=file_record.size_bytes + 16)
    
    from urllib.parse import quote
    filename_encoded = quote(file_record.filename)
    return StreamingResponse(
        decrypted_generator,
        media_type=file_record.mime_type,
        headers={"Content-Disposition": f"attachment; filename*=utf-8''{filename_encoded}"}
    )

def _get_valid_link(db: Session, token: str) -> models.Link:
    link = db.query(models.Link).filter(models.Link.token == token).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")
    
    if not link.is_active:
        raise HTTPException(status_code=410, detail="Link revoked")
        
    if link.expires_at and datetime.utcnow() > link.expires_at:
        raise HTTPException(status_code=410, detail="Link expired")
        
    # Max clicks checked at download time or here? 
    # If checked here, "viewing info" might show "expired" which is good.
    if link.max_clicks is not None and link.click_count >= link.max_clicks:
        raise HTTPException(status_code=410, detail="Link has been used up")
        
    if link.max_clicks is not None and link.click_count >= link.max_clicks:
        raise HTTPException(status_code=410, detail="Link has been used up")
        
    return link


@router.get("/active", response_model=List[schemas.LinkRead])
def read_active_links(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve active links created by the current user.
    """
    links = db.query(models.Link).filter(
        models.Link.created_by_id == current_user.id,
        models.Link.is_active == True
    ).offset(skip).limit(limit).all()
    return links

@router.post("/{token}/revoke", response_model=schemas.LinkRead)
def revoke_link(
    token: str,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
    _ = Depends(deps.RoleChecker(deps.Permission.CREATE_LINK))
) -> Any:
    """
    Revoke a link.
    """
    link = db.query(models.Link).filter(models.Link.token == token).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")
    if link.created_by_id != current_user.id and not current_user.is_superuser:
        raise HTTPException(status_code=403, detail="Not enough permissions")
        
    link.is_active = False
    db.commit()
    db.refresh(link)
    
    audit_service.log(
        db=db,
        action="REVOKE_LINK",
        ip_address=request.client.host,
        user_id=current_user.id,
        resource_id=link.token,
        details=f"Revoked link for File ID: {link.file_id}"
    )
    
    return schemas.LinkRead(
        token=str(link.token),
        expires_at=link.expires_at,
        max_clicks=link.max_clicks,
        is_protected=bool(link.password_hash)
    )

@router.get("/{token}/qr")
def get_link_qr(
    token: str,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
):
    """
    Generate QR code for the link.
    """
    link = _get_valid_link(db, token)
    
    # Construct full URL (assuming localhost or configured domain)
    # request.base_url gives scheme://host:port/
    # Frontend path: /share/{token}
    # Let's just encode the Token for now, or a fake URL.
    # Best: Encode the FULL URL.
    # e.g. http://localhost:3000/share/{token}
    
    base_url = str(request.base_url).rstrip("/")
    link_url = f"{base_url}/api/v1/links/{token}/download" # Direct download or access?
    # Let's encode the download URL.
    
    import qrcode
    import io
    img = qrcode.make(link_url)
    buf = io.BytesIO()
    img.save(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")

