from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class LinkCreate(BaseModel):
    file_id: int
    password: Optional[str] = None
    expires_minutes: Optional[int] = 60 # Default 1 hour
    max_clicks: Optional[int] = None

class LinkRead(BaseModel):
    token: str
    expires_at: Optional[datetime]
    max_clicks: Optional[int]
    is_protected: bool # True if password exists
    
class LinkAccess(BaseModel):
    password: Optional[str] = None
