import sqlite3
from datetime import datetime

conn = sqlite3.connect('database.db')
conn.row_factory = sqlite3.Row
cursor = conn.cursor()
cursor.execute("SELECT id, name, email, message, created_at FROM contacts ORDER BY id ASC")
submissions = cursor.fetchall()
conn.close()

# Create formatted text file
with open('user_submissions.txt', 'w', encoding='utf-8') as f:
    f.write("=" * 100 + "\n")
    f.write(" " * 30 + "USER SUBMISSIONS REPORT\n")
    f.write("=" * 100 + "\n\n")
    
    f.write(f"{'S.No':<6} {'ID':<5} {'Name':<20} {'Email':<30} {'Message':<25} {'Submitted Date':<20}\n")
    f.write("-" * 100 + "\n")
    
    for idx, row in enumerate(submissions, 1):
        message = row['message'][:23] + ".." if len(row['message']) > 25 else row['message']
        f.write(f"{idx:<6} {row['id']:<5} {row['name']:<20} {row['email']:<30} {message:<25} {row['created_at']:<20}\n")
    
    f.write("-" * 100 + "\n")
    f.write(f"\nTotal Submissions: {len(submissions)}\n")
    f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write("=" * 100 + "\n")

print(f"✅ Created user_submissions.txt with {len(submissions)} submissions")
