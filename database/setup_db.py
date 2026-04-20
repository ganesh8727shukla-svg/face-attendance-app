import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# STUDENTS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll_number TEXT,
    folder_path TEXT,
    registration_date TEXT
)
""")

# TEACHERS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    username TEXT,
    password_hash TEXT
)
""")

# TIMETABLE TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS timetable (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    teacher_id INTEGER,
    subject TEXT,
    branch TEXT,
    year TEXT,
    room_no TEXT,
    lecture_time TEXT,
    duration INTEGER
)
""")

# ATTENDANCE TABLE
cursor.execute("""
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
""")

conn.commit()
conn.close()

print("✅ Database and tables created successfully!")