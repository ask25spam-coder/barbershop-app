import tkinter as tk
from tkinter import messagebox

# Function to show booking details and return to the homepage
def show_booking_page(username, booking_id, booking_date, booking_time, services):
    def return_home():
        messagebox.showinfo("Return", "Returning to home page")
        root.destroy()  

    # window
    root = tk.Tk()
    root.title("Booking Details")
    root.geometry("700x400")
    root.resizable(False, False)
    root.config(bg="#424141")

    # Title
    title_label = tk.Label(root, text=f"{username}'s Booking Details", font=("Arial", 20, "bold"),bg="#424141",fg="white")
    title_label.pack(pady=10)

    # Frame 
    info_frame = tk.Frame(root,bg="#424141")
    info_frame.pack(pady=10, padx=20, fill="both", expand=True)

    # Booking info
    booking_info = {
        "Booking ID": booking_id,
        "Booking Date": booking_date,
        "Time": booking_time,
        "Selected Services": services}

    # Display booking 
    for i, (key, value) in enumerate(booking_info.items()):
        tk.Label(info_frame, text=f"{key}:", font=("Arial", 18, "bold"),bg="#424141",fg="white").grid(row=i, column=0, sticky="w", pady=5)
        tk.Label(info_frame, text=value, font=("Arial", 18),bg="#424141",fg="white").grid(row=i, column=1, sticky="w", pady=5)

    # Return to homepagebutton
    return_button = tk.Button(root, text="Return Home Page", font=("Arial", 16), command=return_home)
    return_button.pack(side="bottom", anchor="e", padx=20, pady=20)

    root.mainloop()


show_booking_page(
    username="Derek Rae",
    booking_id="BKG987",
    booking_date="15/12/25",
    booking_time="14:30",
    services="Haircut,Shave"
)
