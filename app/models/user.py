from sqlalchemy import Boolean, Column, Integer, String
from app.db.base_class import Base

class User(Base):
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean(), default=True)
    is_superuser = Column(Boolean(), default=False)
    mfa_secret = Column(String, nullable=True) # Base32 encoded secret
    role = Column(String, default="USER") # USER, ADMIN, GUEST
