import tkinter as tk
from tkinter import messagebox
# Functions
def return_to_login():
    messagebox.showinfo("Returning", "Navigating back to login page...")
  
  # Setting up window
  
root = tk.Tk()
root.title("Password Reset Successful")
root.config(bg="#424141")
root.geometry("1200x700")

# Center  window
def center_window(win):
    win.update_idletasks()
    width = win.winfo_width()
    height = win.winfo_height()
    x = (win.winfo_screenwidth() // 2) - (width // 2)
    y = (win.winfo_screenheight() // 2) - (height // 2)
    win.geometry(f"{width}x{height}+{x}+{y}")

center_window(root)

# Successful passowrd change
success_label = tk.Label(root,text="Password Has Been Reset!",font=("Arial", 36, "bold"),fg="#00FF00",bg="#424141")
success_label.pack(pady=40)

# Return Button
return_button = tk.Button(root, text="Return to Login Page", font=("Arial", 24), bg="#16A34A", fg="white", activebackground="#15803D",width=18,command=return_to_login)
return_button.pack(pady=20)

root.mainloop()
