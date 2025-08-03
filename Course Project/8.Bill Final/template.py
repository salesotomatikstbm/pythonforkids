import tkinter as tk

# Create main window
window = tk.Tk()
window.title("Fruit Bill Calculator")
window.state("zoomed")  
window.configure(bg="white")

# Title
tk.Label(window, text="Your Name", font=("Arial", 20, "bold"), bg="white").grid(row=0, column=0, columnspan=3, pady=20)


# Run the app
window.mainloop()
