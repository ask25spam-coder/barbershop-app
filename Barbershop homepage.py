import tkinter as tk
from tkinter import messagebox
# Functions for each menu option

def launch_barber_login():
    messagebox.showinfo("Barber Login", "Barber login page coming soon!")


def launch_customer_homepage():
    messagebox.showinfo("Customer Homepage", "Customer homepage coming soon!")

# Center the main window
def center_window(win, width, height):
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    win.geometry(f"{width}x{height}+{x}+{y}")

# GUI Setup
root = tk.Tk()
root.title("Welcome to Adrian's Barbershop")
root.config(bg="#424141")
center_window(root, 800, 600)

title = tk.Label( root, text="Welcome to Adrian's Barbershop",font=("Arial", 28, "bold"), bg="#424141", fg="white")
title.pack(pady=40)

# Frame 

main_frame = tk.Frame(root, bg="#424141")
main_frame.pack(padx=20, pady=20)

# Center button section

button_frame = tk.Frame(main_frame, bg="#424141")
button_frame.grid(row=0, column=1, padx=10)

button_style = {"font": ("Arial", 21),"width": 18,"height": 2,"bg": "#EA1818","fg": "white","activebackground": "#E2311E"}

barber_btn = tk.Button(button_frame, text="Barber Login", command=launch_barber_login, **button_style)
barber_btn.pack(pady=50)

customer_btn = tk.Button(button_frame, text="Customer Homepage", command=launch_customer_homepage, **button_style)
customer_btn.pack(pady=50)

root.mainloop()
