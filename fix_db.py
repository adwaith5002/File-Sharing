import sqlite3

conn = sqlite3.connect('sql_app.db')
cursor = conn.cursor()

# Check existing columns in file table
cursor.execute('PRAGMA table_info(file)')
existing_columns = [col[1] for col in cursor.fetchall()]
print(f"Existing columns in file table: {existing_columns}")

# Add signature column if missing
if 'signature' not in existing_columns:
    cursor.execute('ALTER TABLE file ADD COLUMN signature TEXT')
    print("Added signature column to file table")
else:
    print("signature column already exists")

conn.commit()
conn.close()
print("Database updated successfully!")
