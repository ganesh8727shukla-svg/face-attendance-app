import tkinter as tk
from tkinter import messagebox
import os
import cv2
import pandas as pd
from face_attendance import run_attendance
from email_service import send_attendance_email


# -----------------------------
# START ATTENDANCE
# -----------------------------
def start_attendance():
    try:
        messagebox.showinfo("Attendance", "Starting Face Recognition Attendance")
        run_attendance()
    except Exception as e:
        messagebox.showerror("Error", str(e))


# -----------------------------
# ADD STUDENT WINDOW
# -----------------------------
def add_student():

    add_window = tk.Toplevel(root)
    add_window.title("Add Student")
    add_window.geometry("350x250")

    tk.Label(add_window, text="Student Name", font=("Arial",12)).pack(pady=10)

    name_entry = tk.Entry(add_window, width=30)
    name_entry.pack(pady=5)


    def capture_faces():

        name = name_entry.get().strip()

        if name == "":
            messagebox.showerror("Error", "Please enter student name")
            return

        # create student folder
        folder = os.path.join("student_data", name)

        if not os.path.exists("student_data"):
            os.makedirs("student_data")

        if not os.path.exists(folder):
            os.makedirs(folder)

        cap = cv2.VideoCapture(0)

        if not cap.isOpened():
            messagebox.showerror("Camera Error", "Unable to access webcam")
            return

        count = 0

        messagebox.showinfo("Camera", "Capturing 20 images.\nLook at camera from different angles.")

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            # display instruction text
            cv2.putText(frame,
                        f"Capturing Image {count+1}/20",
                        (10,30),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0,255,0),
                        2)

            cv2.imshow("Face Capture", frame)

            file_path = os.path.join(folder, f"{count}.jpg")
            cv2.imwrite(file_path, frame)

            count += 1

            key = cv2.waitKey(500)

            if count >= 20:
                break

            if key == 27:  # ESC key
                break

        cap.release()
        cv2.destroyAllWindows()

        messagebox.showinfo("Success", f"{name} added successfully!")


    tk.Button(add_window,
              text="Capture Face",
              width=20,
              command=capture_faces).pack(pady=20)


# -----------------------------
# VIEW ATTENDANCE
# -----------------------------
def view_attendance():

    if not os.path.exists("attendance.xlsx"):
        messagebox.showerror("Error", "No attendance file found")
        return

    try:
        df = pd.read_excel("attendance.xlsx")
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return

    report = tk.Toplevel(root)
    report.title("Attendance Report")
    report.geometry("700x400")

    text = tk.Text(report)
    text.pack(expand=True, fill="both")

    text.insert(tk.END, df.to_string(index=False))


# -----------------------------
# SEND EMAIL
# -----------------------------
def send_email():

    try:
        send_attendance_email()
        messagebox.showinfo("Email", "Attendance email sent successfully")
    except Exception as e:
        messagebox.showerror("Email Error", str(e))


# -----------------------------
# MAIN GUI
# -----------------------------
root = tk.Tk()

root.title("Face Recognition Attendance System")
root.geometry("400x420")
root.resizable(False, False)

title = tk.Label(root,
                 text="Face Recognition Attendance",
                 font=("Arial",16,"bold"))

title.pack(pady=20)


btn1 = tk.Button(root,
                 text="Start Attendance",
                 width=30,
                 height=2,
                 command=start_attendance)

btn1.pack(pady=10)


btn2 = tk.Button(root,
                 text="Add Student",
                 width=30,
                 height=2,
                 command=add_student)

btn2.pack(pady=10)


btn3 = tk.Button(root,
                 text="View Attendance Report",
                 width=30,
                 height=2,
                 command=view_attendance)

btn3.pack(pady=10)


btn4 = tk.Button(root,
                 text="Send Attendance Email",
                 width=30,
                 height=2,
                 command=send_email)

btn4.pack(pady=10)


exit_btn = tk.Button(root,
                     text="Exit",
                     width=30,
                     height=2,
                     command=root.quit)

exit_btn.pack(pady=10)


root.mainloop()