import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class AuditLog(Base):
    id = Column(Integer, primary_key=True, index=True)
    action = Column(String, nullable=False) # UPLOAD, DOWNLOAD, DELETE, REVOKE, LOGIN
    
    user_id = Column(Integer, ForeignKey("user.id"), nullable=True) # Nullable because unauth downloaders exist
    ip_address = Column(String, nullable=False)
    
    resource_id = Column(String, nullable=True) # e.g., File ID or Link Token
    details = Column(String, nullable=True) # JSON or text details
    
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
