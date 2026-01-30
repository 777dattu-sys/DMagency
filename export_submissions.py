import sqlite3
import csv
from datetime import datetime

# Export all data from database to CSV file
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute("SELECT id, name, email, message, created_at FROM contacts ORDER BY created_at DESC")
submissions = cursor.fetchall()
conn.close()

# Write to CSV file
with open('user_submissions.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['ID', 'Name', 'Email', 'Message', 'Submitted Date'])
    
    for submission in submissions:
        writer.writerow(submission)

print(f"✅ Exported {len(submissions)} submissions to user_submissions.csv")
