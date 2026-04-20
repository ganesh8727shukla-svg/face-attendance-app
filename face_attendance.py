import cv2
import face_recognition
import os
import numpy as np
import pandas as pd
from datetime import datetime
import smtplib
from email.message import EmailMessage
import time


def run_attendance():

    # =========================
    # EMAIL CONFIG
    # =========================
    FROM_EMAIL = "ganesh8727shukla@gmail.com"
    APP_PASSWORD = "nlqnemxwbxarcila"
    TO_EMAIL = "mamatashukla4566@gmail.com"


    # =========================
    # SEND EMAIL FUNCTION
    # =========================
    def send_email():
        print("📧 Sending email...")

        msg = EmailMessage()
        msg['Subject'] = 'Attendance Sheet'
        msg['From'] = FROM_EMAIL
        msg['To'] = TO_EMAIL

        msg.set_content(f"""
Attendance Report

Date: {datetime.now().strftime("%Y-%m-%d")}

This is an automated attendance report generated using Face Recognition System.

Regards,
Ganesh
""")

        try:
            with open("attendance.xlsx", "rb") as f:
                msg.add_attachment(
                    f.read(),
                    maintype='application',
                    subtype='octet-stream',
                    filename='attendance.xlsx'
                )
        except:
            print("❌ File not found!")
            return

        try:
            print("Connecting to Gmail...")
            server = smtplib.SMTP_SSL('smtp.gmail.com', 465)

            print("Logging in...")
            server.login(FROM_EMAIL, APP_PASSWORD)

            print("Sending email...")
            server.send_message(msg)

            server.quit()
            print("✅ Email sent successfully!")

        except Exception as e:
            print("❌ Email error:", e)


    # =========================
    # STUDENT IMAGES PATH
    # =========================
    path = "student_data"

    if not os.path.exists(path):
        print(f"Error: The folder '{path}' does not exist!")
        return


    images = []
    classNames = []

    for student in os.listdir(path):
        student_folder = os.path.join(path, student)

        if os.path.isdir(student_folder):
            for file in os.listdir(student_folder):

                img_path = os.path.join(student_folder, file)
                img = cv2.imread(img_path)

                if img is not None:
                    images.append(img)
                    classNames.append(student)

    print(f"Loaded {len(classNames)} images")


    # =========================
    # ENCODE FACES
    # =========================
    def findEncodings(images):

        encodeList = []

        for img in images:

            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            encodes = face_recognition.face_encodings(img)

            if len(encodes) > 0:
                encodeList.append(encodes[0])

        return encodeList


    encodeListKnown = findEncodings(images)

    if len(encodeListKnown) == 0:
        print("No face encodings found!")
        return

    print("Encoding Complete")


    # =========================
    # ATTENDANCE DICTIONARY
    # =========================
    attendance_count = {name: 0 for name in set(classNames)}


    # =========================
    # PARAMETERS
    # =========================
    total_scans = 6
    scan_time_sec = 5
    wait_time_sec = 5


    # =========================
    # START SCANNING
    # =========================
    for scan_round in range(1, total_scans + 1):

        print(f"Starting scan {scan_round}")

        cap = cv2.VideoCapture(0)

        if not cap.isOpened():
            print("Camera error!")
            return


        start_time = time.time()

        recognized_in_this_round = set()


        while time.time() - start_time < scan_time_sec:

            success, img = cap.read()

            if not success:
                continue


            imgSmall = cv2.resize(img,(0,0),fx=0.25,fy=0.25)

            imgSmall = cv2.cvtColor(imgSmall,cv2.COLOR_BGR2RGB)


            faces = face_recognition.face_locations(imgSmall)

            encodes = face_recognition.face_encodings(imgSmall,faces)


            for encodeFace,faceLoc in zip(encodes,faces):

                matches = face_recognition.compare_faces(encodeListKnown,encodeFace)

                faceDis = face_recognition.face_distance(encodeListKnown,encodeFace)


                if len(faceDis) > 0:

                    matchIndex = np.argmin(faceDis)


                    if matches[matchIndex]:

                        name = classNames[matchIndex]


                        if name not in recognized_in_this_round:

                            attendance_count[name]+=1

                            recognized_in_this_round.add(name)


                        y1,x2,y2,x1 = faceLoc

                        y1,x2,y2,x1 = y1*4,x2*4,y2*4,x1*4


                        cv2.rectangle(img,(x1,y1),(x2,y2),(0,255,0),2)

                        cv2.putText(img,name,(x1,y1-10),

                                    cv2.FONT_HERSHEY_SIMPLEX,

                                    0.8,(0,255,0),2)


            cv2.imshow("Attendance System",img)


            if cv2.waitKey(1) & 0xFF == ord('q'):
                break


        cap.release()

        cv2.destroyAllWindows()

        time.sleep(wait_time_sec)


    # =========================
    # FINAL ATTENDANCE
    # =========================
    data = []


    for name,count in attendance_count.items():

        status = "Present" if count>=4 else "Absent"

        data.append([name,count,status,datetime.now().strftime("%H:%M:%S")])


    df = pd.DataFrame(data,columns=["Name","Count","Status","Time"])


    df.to_excel("attendance.xlsx",index=False)


    print("Attendance saved")


    send_email()