from flask import Flask, render_template, request
import sqlite3
import csv
from datetime import datetime
import os

app = Flask(__name__)

# Vercel Configuration
# Vercel file system is read-only except for /tmp.
if os.environ.get('VERCEL'):
    BASE_DIR = '/tmp'
else:
    BASE_DIR = '.'

DB_PATH = os.path.join(BASE_DIR, 'database.db')

# Create Database
def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    message = None
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        msg = request.form.get('message')

        if name and email and msg:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("INSERT INTO contacts (name, email, message) VALUES (?, ?, ?)",
                         (name, email, msg))
            conn.commit()
            conn.close()
            
            # Save to CSV file
            csv_file = os.path.join(BASE_DIR, 'user_submissions.csv')
            file_exists = os.path.isfile(csv_file)
            
            with open(csv_file, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                if not file_exists:
                    writer.writerow(['ID', 'Name', 'Email', 'Message', 'Submitted Date'])
                writer.writerow([cursor.lastrowid, name, email, msg, datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
            
            # Save to formatted text file
            save_formatted_submissions()
            
            message = "Thank you! Your message has been saved successfully."
        else:
            message = "Please fill all fields."

    return render_template('contact.html', message=message)

def save_formatted_submissions():
    """Save submissions to a formatted text file"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, message, created_at FROM contacts ORDER BY id ASC")
    submissions = cursor.fetchall()
    conn.close()
    
    with open(os.path.join(BASE_DIR, 'user_submissions.txt'), 'w', encoding='utf-8') as f:
        f.write("=" * 100 + "\n")
        f.write(" " * 30 + "USER SUBMISSIONS REPORT\n")
        f.write("=" * 100 + "\n\n")
        
        f.write(f"{'S.No':<6} {'ID':<5} {'Name':<20} {'Email':<30} {'Message':<25} {'Submitted Date':<20}\n")
        f.write("-" * 100 + "\n")
        
        for idx, row in enumerate(submissions, 1):
            # Truncate long fields for display
            message = row['message'][:23] + ".." if len(row['message']) > 25 else row['message']
            f.write(f"{idx:<6} {row['id']:<5} {row['name']:<20} {row['email']:<30} {message:<25} {row['created_at']:<20}\n")
        
        f.write("-" * 100 + "\n")
        f.write(f"\nTotal Submissions: {len(submissions)}\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 100 + "\n")

@app.route('/admin/submissions')
def submissions():
    # Check for password in query parameters
    password = request.args.get('pwd', '')
    if password != 'admin123':  # Change this password!
        return render_template('admin_login.html'), 401
    
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, message, created_at FROM contacts ORDER BY created_at DESC")
    submissions = cursor.fetchall()
    conn.close()
    return render_template('submissions.html', submissions=submissions)

if __name__ == '__main__':
    app.run(debug=True)
