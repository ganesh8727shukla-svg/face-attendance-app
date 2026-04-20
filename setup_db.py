# setup_db.py
import sqlite3

import attendancemodule

conn = sqlite3.connect('database.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll_number TEXT,
    folder_path TEXT,
    registration_date TEXT
)
''')

c.execute('''
CREATE TABLE IF NOT EXISTS teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    username TEXT,
    password_hash TEXT
)
''')

c.execute('''
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    teacher_id INTEGER,
    lecture TEXT,
    room_no TEXT,
    date TEXT,
    count INTEGER,
    status TEXT
)
''')

conn.commit()
conn.close()

print("Database and tables created successfully!")


