import tkinter as tk
from tkinter import messagebox

# Function to get selected services
def submit_services():
    selected = [service for service, var in service_vars.items() if var.get()]
    if not selected:
        messagebox.showwarning("No Selection","Please select at least one service.")
    else:
        messagebox.showinfo("Selected Services",f"You selected: {', '.join(selected)}")

# Main window
root = tk.Tk()
root.title("Barber Menu")
root.geometry("900x500")
root.resizable(False, False)
root.config(bg="#4b4747")


# Title
title_label = tk.Label(root, text="Select Services", font=("Arial", 18, "bold"),bg="#4b4747",fg="white")
title_label.pack(pady=20)

# Frame 
services_frame = tk.Frame(root,bg="#4b4747")
services_frame.pack(pady=10, padx=20)

# Services list
services_list = ["Haircut", "Shave", "Beard Trim","Trim and Haircut","Low Taper Fade"]

# Dictionary to hold services
service_vars = {}

# Create checkbox
for service in services_list:
    var = tk.BooleanVar()
    chk = tk.Checkbutton(services_frame, text=service, variable=var, font=("Arial", 12),bg="#4b4747",fg="white")
    chk.pack(anchor= "w", pady=2)
    service_vars[service] = var

# Submit button
submit_btn = tk.Button(root, text="Confirm Selection", font=("Arial", 12, "bold"), command=submit_services)
submit_btn.pack(pady=20)

root.mainloop()
