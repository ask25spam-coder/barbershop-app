import tkinter as tk
from tkinter import messagebox

def submit():
    username = entry_username.get()
    password = entry_password.get()
    confirm = entry_confirm.get()

    if not username or not password or not confirm:
        messagebox.showwarning("Missing Info", "Please fill in all fields.")
        return

    if password != confirm:
        messagebox.showerror("Password Error", "Passwords do not match!")
    
    if len(password) < 6:
        messagebox.showerror("Password Error", "Password must be at least 6 characters long.")
        return
    
    else:
        messagebox.showinfo("Success",f"Welcome, {username}!")

# Main window
root = tk.Tk()
root.title("Login Form")
root.geometry("900x500")
root.config(bg="#4b4747")

# Username
tk.Label(root, text="Username",font=("Arial", 24),bg="#424141",fg="white").pack(pady=5)
entry_username = tk.Entry(root,width=40,)
entry_username.pack()

# Password
tk.Label(root, text="Password",font=("Arial", 24),bg="#424141",fg="white").pack(pady=5)
entry_password = tk.Entry(root,width=40, show="*")
entry_username.pack(ipady=5)
entry_password.pack()

# Confirm Password
tk.Label(root, text="Confirm Password",font=("Arial", 24),bg="#424141",fg="white").pack(pady=5)
entry_confirm = tk.Entry(root,width=40, show="*")
entry_confirm.pack(ipady=10)
entry_confirm.pack()

#Enter
tk.Button(root, text="Enter", font=("Arial", 18),bg="#1BB41B",fg="white",command=submit).pack(pady=20)
entry_enter = tk.Entry(root,width=40, show="*")
entry_confirm.pack(ipady=5)

root.mainloop()


