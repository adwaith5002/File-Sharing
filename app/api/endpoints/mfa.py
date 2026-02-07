from typing import Any
import base64
import io
from fastapi import APIRouter, Depends, HTTPException, Body
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import pyotp
import qrcode
from app import models, schemas
from app.api import deps
from app.core.config import settings

router = APIRouter()

@router.post("/setup")
def setup_mfa(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Generate a new TOTP secret for the user.
    Returns the secret and a QR code URL (or we can return the image directly in a separate endpoint).
    Here we return the secret and provision URI.
    """
    if current_user.mfa_secret:
         raise HTTPException(status_code=400, detail="MFA already setup")
         
    secret = pyotp.random_base32()
    
    # We DO NOT save it yet, or we save it temporarily? 
    # Usually we save it only after verification. 
    # But for simplicity in this project, we might update it but mark as "not verified" or just overwrite.
    # Let's return it to client, client must verify to "lock it in"?
    # For now: Update user with secret, but client must verify to be useful?
    # Better flow: return secret, client sends code, THEN we save secret.
    # Exception: To verify, we need the secret. So we return secret, but `is_mfa_enabled` flag?
    # Our rubric says "Multi-Factor Authentication".
    # User model has `mfa_secret`. If it is NOT NULL, we assume "pending" or "active"? 
    # Let's assume if `mfa_secret` is present, it is active.
    # Wait, if I set it now, user gets locked out if they don't scan it immediately.
    # So:
    # 1. Generate secret.
    # 2. Return secret to user.
    # 3. User sends code + secret (or we cache secret? No stateless).
    # 4. We verify code against SENT secret.
    # 5. If valid, we SAVE secret to DB.
    
    provisioning_uri = pyotp.totp.TOTP(secret).provisioning_uri(name=current_user.email, issuer_name="SecureFileShare")
    
    return {
        "secret": secret,
        "provisioning_uri": provisioning_uri
    }

@router.post("/verify")
def verify_mfa_setup(
    otp: str = Body(..., embed=True),
    secret: str = Body(..., embed=True),
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Verify the OTP code against the provided secret to enable MFA.
    """
    totp = pyotp.TOTP(secret)
    if not totp.verify(otp):
        raise HTTPException(status_code=400, detail="Invalid code")
        
    # Save secret to user
    current_user.mfa_secret = secret
    db.commit()
    return {"msg": "MFA enabled successfully"}

@router.get("/qr")
def get_qr_code(
    uri: str,
    current_user: models.User = Depends(deps.get_current_active_user),
):
    """
    Generate QR code for the provisioning URI.
    """
    img = qrcode.make(uri)
    buf = io.BytesIO()
    img.save(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")
