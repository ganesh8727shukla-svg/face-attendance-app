# 🎓 Face Attendance System

A simple AI-based Face Recognition Attendance System built using Python.
It detects faces using a webcam, marks attendance, saves it in Excel, and sends it via email.

---

## 🚀 Features

* 👤 Add student with live face capture
* 📸 Face recognition for attendance
* 📊 Saves attendance in `attendance.xlsx`
* 📧 Sends attendance via email
* 🖥️ GUI-based system

---

## ▶️ Steps to Run the Program

### 1️⃣ Open Terminal & Go to Project Folder

```bash
cd FaceAttendanceApp
```

---

### 2️⃣ Create Virtual Environment (first time only)

```bash
python -m venv venv
```

---

### 3️⃣ Activate Virtual Environment

**Windows (PowerShell):**

```bash
venv\Scripts\Activate
```

**Windows (CMD):**

```bash
venv\Scripts\activate.bat
```

👉 If PowerShell shows error:

```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

### 4️⃣ Install Required Libraries

```bash
pip install -r requirements.txt
```

---

### 5️⃣ Run the Application

```bash
python gui.py
```

👉 This will open the main GUI window.

---

## 👤 Add Student

1. Click **Add Student**
2. Enter name
3. Click **Capture Face**
4. Images saved in:

```
student_data/StudentName/
```

---

## 🎥 Attendance Process

* Start attendance from GUI
* Camera detects faces
* Attendance saved in:

```
attendance.xlsx
```

* Email sent automatically

---

## 📧 Email Setup

* Enable Gmail **2-Step Verification**
* Generate **App Password**
* Add in code:

```python
FROM_EMAIL = "your_email@gmail.com"
APP_PASSWORD = "your_app_password"
```

---

## 🔧 Compile to EXE (Optional)

```bash
pip install pyinstaller
pyinstaller --onefile --windowed gui.py
```

Output:

```
dist/gui.exe
```

---

## ⚠️ Important

Do NOT upload:

```
venv/
student_data/
__pycache__/
attendance.xlsx
```

---

## 👨‍💻 Author

Ganesh Shukla

---
