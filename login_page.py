import tkinter as tk
from tkinter import messagebox
import sqlite3


# DATABASE CONNECTION
def connect_db():
    return sqlite3.connect("database.db")


# LOGIN FUNCTION
def login():

    username = username_entry.get()
    password = password_entry.get()

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM teachers WHERE username=? AND password_hash=?",
        (username, password)
    )

    user = cursor.fetchone()

    conn.close()

    if user:
        messagebox.showinfo("Success", "Teacher Login Successful")

        root.destroy()

        import teacher_dashboard
        teacher_dashboard.open_dashboard()

    else:
        messagebox.showerror("Error", "Invalid username or password")


# REGISTER WINDOW
def open_register():

    register = tk.Toplevel(root)
    register.title("Teacher Register")
    register.geometry("300x250")

    tk.Label(register, text="Name").pack(pady=5)
    name_entry = tk.Entry(register)
    name_entry.pack()

    tk.Label(register, text="Username").pack(pady=5)
    user_entry = tk.Entry(register)
    user_entry.pack()

    tk.Label(register, text="Password").pack(pady=5)
    pass_entry = tk.Entry(register, show="*")
    pass_entry.pack()


    def register_teacher():

        name = name_entry.get()
        username = user_entry.get()
        password = pass_entry.get()

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO teachers (name, username, password_hash) VALUES (?, ?, ?)",
            (name, username, password)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Teacher Registered Successfully")

        register.destroy()


    tk.Button(register, text="Register", command=register_teacher).pack(pady=20)



# MAIN WINDOW
root = tk.Tk()

root.title("Login - Face Attendance System")
root.geometry("350x300")

tk.Label(root,
         text="Teacher Login",
         font=("Arial",16)).pack(pady=20)


tk.Label(root, text="Username").pack()

username_entry = tk.Entry(root)
username_entry.pack(pady=5)


tk.Label(root, text="Password").pack()

password_entry = tk.Entry(root, show="*")
password_entry.pack(pady=5)


tk.Button(root,
          text="Login",
          width=20,
          command=login).pack(pady=10)


tk.Button(root,
          text="Register",
          width=20,
          command=open_register).pack(pady=5)


root.mainloop()