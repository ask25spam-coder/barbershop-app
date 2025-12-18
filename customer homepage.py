import tkinter as tk
from tkinter import messagebox

# Name of each buttton
def book():
    messagebox.showinfo("Book", "Redirecting to Booking Page")

def reschedule():
    messagebox.showinfo("Reschedule", "Redirecting to Rescheduling Page")

def cancel():
    messagebox.showinfo("Cancel", "Redirecting to Cancellation Page")

def browse_barbers():
    messagebox.showinfo("Browse Barbers", "Showing Barber List")

def browse_services():
    messagebox.showinfo("Browse Services", "Showing Services")

# Main Window
root = tk.Tk()
root.title("Customer Homepage")
root.geometry("1200x700")
root.config(bg="#4b4747")

title = tk.Label(root, text="Welcome to the Barbershop", font=("Arial", 24, "bold"), bg="#4b4747")
title.pack(pady=30)

# Button Style
button_style = {"font": ("Arial", 16),"width": 20,"height": 2, "bg": "black", "fg": "white", "activebackground": "#444"
}

# Buttons
tk.Button(root, text="Book Appointment", command=book, **button_style).pack(pady=10)
tk.Button(root, text="Reschedule Appointment", command=reschedule, **button_style).pack(pady=10)
tk.Button(root, text="Cancel Appointment", command=cancel, **button_style).pack(pady=10)
tk.Button(root, text="Browse Barbers", command=browse_barbers, **button_style).pack(pady=10)
tk.Button(root, text="Browse Services", command=browse_services, **button_style).pack(pady=10)

root.mainloop()

























