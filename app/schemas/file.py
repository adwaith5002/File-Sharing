from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class FileBase(BaseModel):
    filename: str
    size_bytes: int
    mime_type: str

class FileCreate(FileBase):
    pass

class FileRead(FileBase):
    id: int
    created_at: datetime
    # We do NOT return the key here usually, but fo MVP maybe?
    # storage_path hidden
    
    class Config:
        from_attributes = True
