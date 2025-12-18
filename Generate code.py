import tkinter as tk
from tkinter import messagebox
import random
import string

#Generating the verification code
def generate_code():
    code = '' .join(random.choices(string.ascii_uppercase + string.digits, k=6))
    code_label.config(text=code)  

root = tk.Tk()
root.title("Verification Code Generator")
root.geometry("1200x700")
root.config(bg="#424141")

# Title label
title = tk.Label(root, text="Click to Generate Code", font=("Arial", 36),bg="#424141",fg="white")
title.pack(pady=50)

# Display code
code_label = tk.Label(root, text="", font=("Arial",20), fg="blue")
code_label.pack(pady=50)

# Button that generates verification code 
btn = tk.Button(root, text="Generate Code", font=("Arial",20), command=generate_code)
btn.pack(pady=30)

root.mainloop()






