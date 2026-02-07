from typing import List, Any
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.api import deps

router = APIRouter()

@router.get("/", response_model=List[schemas.AuditLogRead])
def read_audit_logs(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_active_user),
    _ = Depends(deps.RoleChecker(deps.Permission.VIEW_AUDIT_LOGS))  # Only ADMIN can view
) -> Any:
    """
    Retrieve audit logs. Only accessible by ADMIN users.
    """
    logs = db.query(models.AuditLog).order_by(models.AuditLog.timestamp.desc()).offset(skip).limit(limit).all()
    return logs
