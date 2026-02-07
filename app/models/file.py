import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, BigInteger
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class File(Base):
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    size_bytes = Column(BigInteger, nullable=False)
    mime_type = Column(String, nullable=False)
    
    # Storage details
    storage_path = Column(String, nullable=False, unique=True) # Path on disk/s3
    
    # Encryption details
    encryption_key_id = Column(String, nullable=True) # If using a KMS, or just salt
    encryption_iv = Column(String, nullable=False) # Base64 encoded IV
    signature = Column(String, nullable=True) # Base64 encoded signature
    
    owner_id = Column(Integer, ForeignKey("user.id"))
    owner = relationship("User", backref="files")
    
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
