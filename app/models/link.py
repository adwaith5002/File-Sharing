import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Link(Base):
    id = Column(Integer, primary_key=True, index=True)
    token = Column(String, unique=True, index=True, nullable=False) # The URL slug
    
    file_id = Column(Integer, ForeignKey("file.id"))
    file = relationship("File", backref="links")
    
    created_by_id = Column(Integer, ForeignKey("user.id"))
    created_by = relationship("User")
    
    # Security
    password_hash = Column(String, nullable=True) # Optional password
    expires_at = Column(DateTime, nullable=True)
    max_clicks = Column(Integer, nullable=True) # Burn on read
    click_count = Column(Integer, default=0)
    
    is_active = Column(Boolean, default=True) # Can be revoked
    
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
