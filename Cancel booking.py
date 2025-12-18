import tkinter as tk
from tkinter import messagebox

def return_home():
    booking_id = entry_booking_id.get()

    if not booking_id:
        messagebox.showwarning("Missing Booking ID", "Please enter your booking ID.")
        return

    messagebox.showinfo("Booking Conformation Sent", f"Booking conformation {booking_id} has been sent!")

# Main window
root = tk.Tk()
root.title("Send Receipt")
root.geometry("700x400")
root.resizable(False, False)
root.config(bg="#424141")

# Title
title_label = tk.Label(root, text="Cancel Booking", font=("Arial", 24, "bold"),bg="#424141",fg="white")
title_label.pack(pady=15)

#Box title
input_heading = tk.Label(root, text="Enter Booking ID:", font=("Arial", 16),bg="#424141",fg="white")
input_heading.pack(pady=5)

# Entry box
entry_booking_id = tk.Entry(root, font=("Arial", 16))
entry_booking_id.pack(ipady=5, padx=20)

# Return to homepagebutton
return_button = tk.Button(root, text="Return HomePage", font=("Arial", 16), command=return_home)
return_button.pack(side="bottom", anchor="e", padx=20, pady=20)

root.mainloop()






