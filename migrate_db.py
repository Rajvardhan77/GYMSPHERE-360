import sqlite3
import os

db_path = os.path.join(os.getcwd(), 'GYMSPHERE', 'gym.db')
if not os.path.exists(db_path):
    # Try current dir
    db_path = 'gym.db'

print(f"Migrating {db_path}...")

conn = sqlite3.connect(db_path)
c = conn.cursor()

columns = [
    ("workout_streak", "INTEGER DEFAULT 0"),
    ("diet_streak", "INTEGER DEFAULT 0"),
    ("last_workout_date", "DATE"),
    ("last_diet_date", "DATE")
]

for col, dtype in columns:
    try:
        c.execute(f"ALTER TABLE users ADD COLUMN {col} {dtype}")
        print(f"Added column {col}")
    except Exception as e:
        print(f"Skipped {col}: {e}")

conn.commit()
conn.close()
print("Done.")
