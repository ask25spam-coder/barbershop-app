import tkinter as tk
from tkinter import messagebox

# Functions
def resend_code():
    messagebox.showinfo("Resend Code", "A new verification code has been sent.")

def confirm_code():
    code = code_entry.get()
    if code.strip() == "":
        messagebox.showwarning("Error", "Please enter the verification code.")
    else:
        messagebox.showinfo("Code Submitted", f"Your entered code: {code}")

# Window Setup
root = tk.Tk()
root.title("Verification Code")
root.config(bg="#424141")
root.geometry("1200x700")

# Center window on the screen
def center_window(win):
    win.update_idletasks()
    width = win.winfo_width()
    height = win.winfo_height()
    x = (win.winfo_screenwidth() // 2) - (width // 2)
    y = (win.winfo_screenheight() // 2) - (height // 2)
    win.geometry(f"{width}x{height}+{x}+{y}")

center_window(root)

# Title
title = tk.Label(root,text="Enter Verification Code",font=("Arial", 36, "bold"),bg="#424141",fg="white")
title.pack(pady=30)


# Frame
input_frame = tk.Frame(root, bg="#424141")
input_frame.pack()

# Entry box
code_label = tk.Label(input_frame, text="Verification Code:", font=("Arial", 24), bg="#424141", fg="white")
code_label.grid(row=0, column=0, padx=10)

code_entry = tk.Entry(input_frame, font=("Arial", 24), width=15)
code_entry.grid(row=0, column=1, padx=10)


# Frames for the button
button_frame = tk.Frame(root, bg="#424141")
button_frame.pack(pady=40)

resend_btn = tk.Button(button_frame,text="Resend Code",font=("Arial", 20),width=12,command=resend_code,bg="#EA1818",fg="white",activebackground="#E2311E")
resend_btn.grid(row=0, column=0, padx=20)

confirm_btn = tk.Button(button_frame,text="Confirm",font=("Arial", 20), width=12, command=confirm_code, bg="#16A34A",fg="white",activebackground="#15803d")
confirm_btn.grid(row=0, column=1, padx=20)

root.mainloop()
