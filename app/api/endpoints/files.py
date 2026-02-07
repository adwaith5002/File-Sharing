from fastapi import APIRouter

import os
import uuid
import base64
from typing import Any
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, Request
from sqlalchemy.orm import Session
from app import models, schemas
from app.api import deps
from app.services.encryption import EncryptionService, generate_key
from app.services.storage import storage
from app.services.audit import audit_service

router = APIRouter()

@router.post("/upload", response_model=schemas.FileRead) # Need FileRead schema
def upload_file(
    request: Request,
    *,
    db: Session = Depends(deps.get_db),
    file: UploadFile = File(...),
    current_user: models.User = Depends(deps.get_current_active_user),
    _ = Depends(deps.RoleChecker(deps.Permission.UPLOAD_FILE))
) -> Any:
    try:
        # 1. Generate Key
        encryption_key = generate_key()
        
        # 2. Setup Encryption Service
        service = EncryptionService(encryption_key)
        
        # 3. Read file content to calculate size and hash
        import hashlib
        
        # Read entire file into memory for small files, or stream for large
        file_content = file.file.read()
        file_size = len(file_content)
        
        # Calculate hash
        file_hash = hashlib.sha256(file_content).digest()
        
        # Reset stream for encryption
        import io
        file_stream = io.BytesIO(file_content)
        
        # file.file is a SpooledTemporaryFile (file-like).
        unique_filename = f"{uuid.uuid4()}"
        
        class GeneratorStream:
            def __init__(self, generator):
                self.generator = generator
                self.buffer = b""
                
            def read(self, size=-1):
                if size == -1:
                    # Read all
                    return b"".join(self.generator)
                
                while len(self.buffer) < size:
                    try:
                        chunk = next(self.generator)
                        self.buffer += chunk
                    except StopIteration:
                        break
                
                data = self.buffer[:size]
                self.buffer = self.buffer[size:]
                return data

        # Use file_stream as input to encrypt_stream
        encrypted_stream = GeneratorStream(service.encrypt_stream(file_stream))
        
        # 4. Save
        saved_path = storage.save_file(encrypted_stream, unique_filename)
        
        # Calculate Signature
        from app.services.encryption import sign_digest
        file_signature = sign_digest(file_hash)
        
        # 5. DB Record
        file_record = models.File(
            filename=file.filename,
            size_bytes=file_size, 
            mime_type=file.content_type or "application/octet-stream",
            storage_path=saved_path,
            encryption_iv="prefix", 
            encryption_key_id=base64.b64encode(encryption_key).decode(), 
            signature=file_signature,
            owner_id=current_user.id
        )
        db.add(file_record)
        db.commit()
        db.refresh(file_record)
        
        # Audit Log
        audit_service.log(
            db=db,
            action="UPLOAD",
            ip_address=request.client.host,
            user_id=current_user.id,
            resource_id=str(file_record.id),
            details=f"Filename: {file_record.filename}"
        )
        
        return file_record
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Upload failed: {str(e)}"
        )

# List endpoint
from typing import List
@router.get("/", response_model=List[schemas.FileRead])
def list_files(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_active_user),
    _ = Depends(deps.RoleChecker(deps.Permission.DOWNLOAD_FILE))
):
    """
    List files uploaded by the current user.
    """
    files = db.query(models.File).filter(models.File.owner_id == current_user.id).offset(skip).limit(limit).all()
    return files


from fastapi.responses import StreamingResponse

@router.get("/{file_id}/download")
def download_file(
    file_id: int,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
    _ = Depends(deps.RoleChecker(deps.Permission.DOWNLOAD_FILE))
):
    file_record = db.query(models.File).filter(models.File.id == file_id).first()
    if not file_record:
        raise HTTPException(status_code=404, detail="File not found")
    if file_record.owner_id != current_user.id and not current_user.is_superuser:
         raise HTTPException(status_code=403, detail="Not enough permissions")
    
    # Audit Log
    audit_service.log(
        db=db,
        action="DOWNLOAD_AUTH",
        ip_address=request.client.host,
        user_id=current_user.id,
        resource_id=str(file_id),
        details="Authorized download"
    )
    
    # 1. Get encrypted stream
    try:
        encrypted_stream = storage.get_file_stream(file_record.storage_path)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="File content not found on server")
    
    # 2. Get Key
    # We stored it base64 encoded
    key = base64.b64decode(file_record.encryption_key_id)
    
    service = EncryptionService(key)
    
    # 3. Decrypt Stream generator
    # We need file size to stop reading? encryption service handles stream.
    # But decrypt_stream expects 'file_size' (bytes_read limit) if we want to be exact?
    # In my implementation, decrypt_stream loop condition: `while bytes_read < file_size`.
    # But wait, `file_record.size_bytes` is the ORIGINAL size. Encrypted size is slightly larger (IV + overhead?).
    # AES-CTR overhead: IV (16 bytes). Ciphertext = Plaintext size.
    # So Encrypted Size = Original + 16.
    # My `decrypt_stream` implementation:
    # `while bytes_read < file_size:` -> expects output size? No, logic was mixed.
    # Let's check `encryption.py` again.
    
    # In encryption.py:
    # `while bytes_read < file_size:` (where file_size was passed in).
    # If I pass the ENCRYPTED FILE SIZE, it works.
    # Encrypted size = 16 + Original.
    # Storage file size = 16 + Original.
    # So I can pass `os.path.getsize(full_path)` or just iterate until EOF?
    # My `decrypt_stream` does `chunk = file_stream.read(CHUNK_SIZE); yield decryptor.update(chunk)`.
    # Wait, the `while bytes_read < file_size` logic on `decrypt_stream` is potentially buggy if I am reading from a file stream that ends naturally?
    # Actually, `read()` returns empty bytes at EOF.
    # So `if not chunk: break` is sufficient.
    # The `bytes_read < file_size` check is extra safety or for offset logic.
    # I should pass usage of `file_record.size_bytes` just in case, but rely on EOF.
    
    # Let's just fix `decrypt_stream` usage here.
    # `storage.get_file_stream` returns a file-like object.
    # pass file_size = file_record.size_bytes + 16 (IV).
    
    decrypted_generator = service.decrypt_stream(encrypted_stream, file_size=file_record.size_bytes + 16)
    
    from urllib.parse import quote
    filename_encoded = quote(file_record.filename)
    return StreamingResponse(
        decrypted_generator,
        media_type=file_record.mime_type,
        headers={"Content-Disposition": f"attachment; filename*=utf-8''{filename_encoded}"}
    )
