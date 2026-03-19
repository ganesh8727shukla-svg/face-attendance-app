import cv2
import face_recognition
import numpy as np
import time
from utils import load_encodings
from datetime import datetime
import sqlite3

def mark_attendance(name):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute("SELECT id FROM students WHERE name=?", (name,))
    result = c.fetchone()

    if result:
        student_id = result[0]

        c.execute("""
        INSERT INTO attendance (student_id, teacher_id, lecture, room_no, date, count, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (student_id, 1, "AI Lecture", "101",
              datetime.now().strftime("%Y-%m-%d"), 1, "Present"))

        conn.commit()

    conn.close()


def start_attendance():
    known_faces, known_names = load_encodings()

    cap = cv2.VideoCapture(0)
    marked_students = set()

    while True:
        print("📸 Camera ON for 1 minute")
        start_time = time.time()

        while time.time() - start_time < 60:
            ret, frame = cap.read()
            if not ret:
                continue

            small = cv2.resize(frame, (0,0), fx=0.25, fy=0.25)
            rgb = small[:, :, ::-1]

            faces = face_recognition.face_locations(rgb)
            encodes = face_recognition.face_encodings(rgb, faces)

            for encodeFace in encodes:
                matches = face_recognition.compare_faces(known_faces, encodeFace)
                faceDis = face_recognition.face_distance(known_faces, encodeFace)

                if len(faceDis) > 0:
                    matchIndex = np.argmin(faceDis)

                    if matches[matchIndex] and faceDis[matchIndex] < 0.5:
                        name = known_names[matchIndex]

                        if name not in marked_students:
                            marked_students.add(name)
                            mark_attendance(name)
                            print(f"{name} marked present")

            cv2.imshow("Attendance", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                cap.release()
                cv2.destroyAllWindows()
                return

        print("⏸ Waiting 5 minutes...")
        time.sleep(300)