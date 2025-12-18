import tkinter as tk
from tkinter import messagebox
from tkinter import font

def submit_email():
    email = email_entry.get()
    if email:
        messagebox.showinfo("Email Submitted", f"You entered: {email}")
    else:
        messagebox.showwarning("Input Needed", "Please enter an email address.")

# Create main window
root = tk.Tk()
root.title("Email Entry")
root.config(bg="#424141")
root.geometry("1200x700")

label = tk.Label(root, text="Enter your email address:",font= ("Arial",36),bg="#424141",fg="white")
root.config(bg="#424141")
label.pack(pady=50)

email_entry = tk.Entry(root,font= ("Arial",22), width=50)
email_entry.pack(pady=50, ipady=10)

# Send_Code_Button
Send_Code_Button = tk.Button(root, text="Send Code",font= ("Arial",20), command=submit_email)
Send_Code_Button.pack(pady=50)

root.mainloop()
