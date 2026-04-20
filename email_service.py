import smtplib
from email.message import EmailMessage


def send_attendance_email():

    FROM_EMAIL = "ganesh8727shukla@gmail.com"
    APP_PASSWORD = "nlqnemxwbxarcila"
    TO_EMAIL = "mamatashukla4566@gmail.com"

    msg = EmailMessage()

    msg['Subject'] = "Attendance Report"
    msg['From'] = FROM_EMAIL
    msg['To'] = TO_EMAIL

    msg.set_content("Attached is the attendance report")

    with open("attendance.xlsx", "rb") as f:
        file_data = f.read()

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename="attendance.xlsx"
    )

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(FROM_EMAIL, APP_PASSWORD)
        smtp.send_message(msg)