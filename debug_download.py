import sys
import traceback
import base64
import os
sys.path.append(".")

try:
    from app.db.session import SessionLocal
    from app import models
    from app.services.storage import storage
    from app.services.encryption import EncryptionService
    from app.core.config import settings
    
    print("Connecting DB...")
    db = SessionLocal()
    
    # Get last uploaded file
    file_record = db.query(models.File).order_by(models.File.id.desc()).first()
    if not file_record:
        print("No files found in DB.")
        sys.exit(0)
        
    print(f"Testing decryption for file: {file_record.filename} (ID: {file_record.id})")
    print(f"Storage Path (Relative): {file_record.storage_path}")
    
    # We rely on storage service to find it
    # But just for debug info:
    full_cpath = os.path.join(settings.UPLOAD_DIR, file_record.storage_path)
    print(f"Expected Full Path: {full_cpath}")
    
    if not os.path.exists(full_cpath):
        print(f"ERROR: File REALLY not found on disk at {full_cpath}")
        # List dir to debug
        print(f"Uploads dir content: {os.listdir(settings.UPLOAD_DIR)}")
        sys.exit(1)
        
    print("File found.")
    
    key = base64.b64decode(file_record.encryption_key_id)
    print(f"Key decoded. Length: {len(key)}")
    
    service = EncryptionService(key)
    
    print("Opening stream...")
    encrypted_stream = storage.get_file_stream(file_record.storage_path)
    
    print("Decrypting stream...")
    # Simulate consumption
    gen = service.decrypt_stream(encrypted_stream, file_size=file_record.size_bytes + 16)
    
    total_bytes = 0
    try:
        for chunk in gen:
            total_bytes += len(chunk)
            # print(f"Got chunk: {len(chunk)}")
        print(f"Decryption successful. Total bytes: {total_bytes}")
    except Exception as e:
        print("Decryption FAILED during stream consumption:")
        traceback.print_exc()

except Exception as e:
    traceback.print_exc()
finally:
    db.close()
