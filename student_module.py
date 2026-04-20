# student_module.py
import cv2
import os
import sqlite3
from datetime import datetime

def register_student(name, roll_number):
    """
    Register a new student by capturing 10 face images from the webcam
    and saving student info to the SQLite database.
    """
    # Create folder to save images
    folder = f'student_data/{name}'
    os.makedirs(folder, exist_ok=True)

    # Connect to SQLite database
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    # Insert student info into students table
    registration_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute(
        "INSERT INTO students (name, roll_number, folder_path, registration_date) VALUES (?, ?, ?, ?)",
        (name, roll_number, folder, registration_date)
    )
    conn.commit()
    conn.close()

    print(f"Student {name} registered in database. Starting face capture...")

    # Start webcam
    cap = cv2.VideoCapture(0)  # Use 0 for laptop webcam; replace with RTSP URL for IP camera
    count = 0
    while count < 10:  # Capture 10 images
        ret, frame = cap.read()
        if not ret:
            continue

        # Show live webcam feed
        cv2.imshow("Capture Face - Press 'c' to take photo", frame)

        # Press 'c' to capture photo
        if cv2.waitKey(1) & 0xFF == ord('c'):
            img_path = f"{folder}/{count}.jpg"
            cv2.imwrite(img_path, frame)
            print(f"Captured image {count + 1} saved to {img_path}")
            count += 1

    cap.release()
    cv2.destroyAllWindows()
    print(f"Registration complete for student: {name}")


# =====================================================
# Run this script directly to register a student
# =====================================================
if __name__ =="__main__":
    print("=== student registration ===")
    name = input("Enter student name:").strip()
    roll_number = input("Enter roll number:").strip()
    register_student(name,roll_number)  