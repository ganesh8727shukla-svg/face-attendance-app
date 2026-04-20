import tkinter as tk
from tkinter import messagebox
import sqlite3
import pandas as pd
import os

from face_attendance import run_attendance
from email_service import send_attendance_email


# -------------------------
# DATABASE CONNECTION
# -------------------------
def connect_db():
    db_path = os.path.abspath("database.db")
    print("Using database:", db_path)
    return sqlite3.connect(db_path)


# -------------------------
# ENSURE TABLES EXIST
# -------------------------
def ensure_tables():

    conn = connect_db()
    cursor = conn.cursor()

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

    conn.commit()
    conn.close()


# -------------------------
# ADD LECTURE
# -------------------------
def add_lecture():

    lecture_window = tk.Toplevel(root)
    lecture_window.title("Add Lecture")
    lecture_window.geometry("300x350")

    tk.Label(lecture_window, text="Subject").pack()
    subject_entry = tk.Entry(lecture_window)
    subject_entry.pack()

    tk.Label(lecture_window, text="Branch").pack()
    branch_entry = tk.Entry(lecture_window)
    branch_entry.pack()

    tk.Label(lecture_window, text="Year").pack()
    year_entry = tk.Entry(lecture_window)
    year_entry.pack()

    tk.Label(lecture_window, text="Room Number").pack()
    room_entry = tk.Entry(lecture_window)
    room_entry.pack()

    tk.Label(lecture_window, text="Duration (minutes)").pack()
    duration_entry = tk.Entry(lecture_window)
    duration_entry.pack()


    def save_lecture():

        subject = subject_entry.get()
        branch = branch_entry.get()
        year = year_entry.get()
        room = room_entry.get()
        duration = duration_entry.get()

        lecture_time = "Now"

        if subject == "" or branch == "" or year == "" or room == "" or duration == "":
            messagebox.showerror("Error", "Please fill all fields")
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            """INSERT INTO timetable 
            (teacher_id, subject, branch, year, room_no, lecture_time, duration) 
            VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (1, subject, branch, year, room, lecture_time, duration)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Lecture Added Successfully")

        lecture_window.destroy()


    tk.Button(
        lecture_window,
        text="Save Lecture",
        width=20,
        command=save_lecture
    ).pack(pady=20)


# -------------------------
# START ATTENDANCE
# -------------------------
def start_attendance():

    messagebox.showinfo("Attendance", "Starting Face Recognition")

    run_attendance()


# -------------------------
# VIEW ATTENDANCE
# -------------------------
def view_attendance():

    try:

        df = pd.read_excel("attendance.xlsx")

        report = tk.Toplevel(root)
        report.title("Attendance Report")

        text = tk.Text(report, width=80, height=20)
        text.pack()

        text.insert(tk.END, df.to_string())

    except:
        messagebox.showerror("Error", "Attendance file not found")


# -------------------------
# SEND EMAIL
# -------------------------
def send_email():

    try:

        send_attendance_email()

        messagebox.showinfo("Email", "Attendance Email Sent")

    except Exception as e:

        messagebox.showerror("Error", str(e))


# -------------------------
# LOGOUT
# -------------------------
def logout():

    root.destroy()
    import login_page


# -------------------------
# MAIN DASHBOARD
# -------------------------
def open_dashboard():

    ensure_tables()   # ✅ THIS CREATES THE TABLE

    global root

    root = tk.Tk()

    root.title("Teacher Dashboard")
    root.geometry("400x400")

    tk.Label(
        root,
        text="Teacher Dashboard",
        font=("Arial", 16)
    ).pack(pady=20)

    tk.Button(
        root,
        text="Add Lecture",
        width=25,
        command=add_lecture
    ).pack(pady=10)

    tk.Button(
        root,
        text="Start Attendance",
        width=25,
        command=start_attendance
    ).pack(pady=10)

    tk.Button(
        root,
        text="View Attendance",
        width=25,
        command=view_attendance
    ).pack(pady=10)

    tk.Button(
        root,
        text="Send Attendance Email",
        width=25,
        command=send_email
    ).pack(pady=10)

    tk.Button(
        root,
        text="Logout",
        width=25,
        command=logout
    ).pack(pady=10)

    root.mainloop()