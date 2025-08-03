import tkinter as tk

# Create main window
window = tk.Tk()
window.title("Chennai Healthy Foods : Fruit Bill Calculator")
window.state("zoomed")  
window.configure(bg="#FFDDC1")

# Title
header_label = tk.Label(window, text="Chennai Healthy Foods : Fruit Bill Calculator", font=("Helvetica", 20, "bold"), bg="#FFDDC1")
header_label.grid(row=0, column=0, columnspan=3, padx=10, pady=20)

# Run the app
window.mainloop()
