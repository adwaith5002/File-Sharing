from sqlalchemy.orm import Session
from app import models

class AuditService:
    @staticmethod
    def log(db: Session, action: str, ip_address: str, user_id: int = None, resource_id: str = None, details: str = None):
        """
        Logs an event to the immutable audit log.
        """
        audit_entry = models.AuditLog(
            action=action,
            user_id=user_id,
            ip_address=ip_address,
            resource_id=resource_id,
            details=details
        )
        db.add(audit_entry)
        db.commit()

audit_service = AuditService()
