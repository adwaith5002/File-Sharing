from datetime import datetime
from typing import Optional, Any
from pydantic import BaseModel

class AuditLogBase(BaseModel):
    action: str
    ip_address: str
    resource_id: Optional[str] = None
    details: Optional[str] = None
    timestamp: datetime

class AuditLogRead(AuditLogBase):
    id: int
    user_id: Optional[int] = None
    
    class Config:
        from_attributes = True
