import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Check table structure
print("Table Structure:")
cursor.execute("PRAGMA table_info(contacts);")
for row in cursor.fetchall():
    print(row)

# Check existing data
print("\nTable Data:")
cursor.execute("SELECT * FROM contacts;")
for row in cursor.fetchall():
    print(row)

conn.close()
