import sys
import traceback
import logging

# Ensure current directory is in python path
sys.path.append(".")

# Setup logging to file
logging.basicConfig(filename='debug_log.txt', level=logging.DEBUG)

try:
    from app.db.session import SessionLocal, engine
    from app import models
    from app.core.security import get_password_hash
    from sqlalchemy import text
    from app.db.base_class import Base

    logging.info("Checking DB connection...")
    db = SessionLocal()
    try:
        db.execute(text("SELECT 1"))
        logging.info("DB Connected.")
    except Exception as e:
        logging.error(f"DB Connection Failed: {e}")
        # Try to re-create tables explicitely here to see if that works
        logging.info("Attempting to create tables...")
        Base.metadata.create_all(bind=engine)
        logging.info("Tables created (if possible).")

    logging.info("Checking User table...")
    try:
        # Check if we can query
        user = db.query(models.User).first()
        logging.info(f"User table accessible. Count: {db.query(models.User).count()}")
    except Exception as e:
        logging.error(f"User query failed (Tables missing?): {e}")
        traceback.print_exc()
        sys.exit(1)
    
    logging.info("Attempting to create debug user...")
    try:
        new_user = models.User(
            email="debug_test_456@example.com",
            hashed_password=get_password_hash("password"),
            is_active=True
        )
        db.add(new_user)
        db.commit()
        logging.info("User created successfully.")
    except Exception as e:
        logging.error("Error creating user:")
        logging.error(traceback.format_exc())
        db.rollback()

except Exception as e:
    logging.error("Top Level Error:")
    logging.error(traceback.format_exc())
finally:
    try:
        db.close()
    except:
        pass
