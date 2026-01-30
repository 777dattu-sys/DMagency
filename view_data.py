import sqlite3
from datetime import datetime

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Get table info
print("=" * 80)
print("DATABASE: database.db")
print("=" * 80)

# Check table structure
print("\n📋 TABLE STRUCTURE:")
print("-" * 80)
cursor.execute("PRAGMA table_info(contacts);")
columns = cursor.fetchall()
for col in columns:
    print(f"  • {col[1].upper():<15} - {col[2]}")

# Check existing data
print("\n" + "=" * 80)
print("📊 ALL USER SUBMISSIONS:")
print("=" * 80)

cursor.execute("SELECT * FROM contacts ORDER BY created_at DESC")
submissions = cursor.fetchall()

if submissions:
    print(f"\n✅ Total Submissions: {len(submissions)}\n")
    for idx, row in enumerate(submissions, 1):
        print(f"Submission #{idx}")
        print("-" * 80)
        print(f"  ID:        {row[0]}")
        print(f"  Name:      {row[1]}")
        print(f"  Email:     {row[2]}")
        print(f"  Message:   {row[3]}")
        print(f"  Date:      {row[4]}")
        print()
else:
    print("\n❌ No submissions found in database.\n")

# Get database file size
import os
db_path = 'database.db'
if os.path.exists(db_path):
    size = os.path.getsize(db_path)
    print("=" * 80)
    print(f"Database File Size: {size} bytes")
    print("=" * 80)

conn.close()
