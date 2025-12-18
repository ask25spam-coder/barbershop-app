import tkinter as tk
from tkinter import messagebox

# Login button
def submit_credentials():
    email = email_entry.get()
    password = password_entry.get()
    
    if not email or not password:
        messagebox.showwarning("Input Error", "Please enter  email or password.")
    else:
        messagebox.showinfo("Login Info", f"Email: {email}\nPassword: {password}")

# Create main window
root = tk.Tk()
root.title("Login Form")
root.geometry("700x500")
root.resizable(False, False)
root.config(bg="#424141")

# Widgets
tk.Label(root, text="Email:", font=("Arial",18),bg="#424141",fg="white").pack(pady=(15, 5))
email_entry = tk.Entry(root, width=40)
root.config(bg="#323232")
email_entry.pack()

tk.Label(root, text="Password:", font=("Arial", 18),bg="#424141",fg="white").pack(pady=(15, 5))
password_entry = tk.Entry(root, width=40, show="*")
root.config(bg="#424141")
password_entry.pack()

tk.Button(root, text="Submit", command=submit_credentials, bg="#4CAF50", fg="white").pack(pady=15)

root.mainloop()


