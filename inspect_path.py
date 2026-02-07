import sys
from app.db.session import SessionLocal
from app import models
sys.path.append(".")

db = SessionLocal()
file_record = db.query(models.File).order_by(models.File.id.desc()).first()
print(f"Filename: {file_record.filename}")
print(f"Storage Path: {file_record.storage_path}")
print(f"ID: {file_record.id}")
db.close()
