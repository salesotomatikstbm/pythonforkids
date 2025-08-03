import tkinter as tk

# Create main window
window = tk.Tk()
window.title("Chennai Healthy Foods : Fruit Bill Calculator")
window.state("zoomed")  
window.configure(bg="#FFDDC1")

# Title
header_label = tk.Label(window, text="Chennai Healthy Foods : Fruit Bill Calculator", font=("Helvetica", 20, "bold"), bg="#FFDDC1")
header_label.grid(row=0, column=0, columnspan=3, padx=10, pady=20)

# Column Headings
fruit_label = tk.Label(window, text="Fruit", font=("Helvetica", 16, "bold"), bg="#FFDDC1")
fruit_label.grid(row=1, column=0, padx=10, pady=10)

price_label = tk.Label(window, text="Price per Kg", font=("Helvetica", 16, "bold"), bg="#FFDDC1")
price_label.grid(row=1, column=1, padx=10, pady=10)

quantity_label = tk.Label(window, text="Quantity", font=("Helvetica", 16, "bold"), bg="#FFDDC1")
quantity_label.grid(row=1, column=2, padx=10, pady=10)


 # Apple
apple_label = tk.Label(window, text="Apple", font=("Helvetica", 14), bg="#FFDDC1")
apple_label.grid(row=2, column=0, padx=10, pady=10,sticky="nsew")

apple_price = tk.Label(window, text="Rs 300", font=("Helvetica", 14), bg="#FFDDC1")
apple_price.grid(row=2, column=1, padx=10, pady=10,sticky="nsew")

apple_quantity = tk.IntVar()
apple_quantity_box = tk.Spinbox(window, from_=0, to=10, textvariable=apple_quantity, font=("Helvetica", 14), width=5)
apple_quantity_box.grid(row=2, column=2, padx=10, pady=10,sticky="nsew")

# Total Label
total_label = tk.Label(window, text="Total Amount: Rs 0", font=("Helvetica", 16, "bold"), bg="white", fg="red")
total_label.grid(row=4, column=0, columnspan=3, padx=10, pady=10,sticky="nsew")


# Function to calculate bill
def calculate_bill():
    total = (apple_quantity.get() * 300) 
    total_label.config(text=f"Total Amount: Rs {total}")

# Buttons
calc_button = tk.Button(window, text="Calculate", font=("Helvetica", 14), command=calculate_bill)
calc_button.grid(row=5, column=0, padx=10, pady=10)



def reset_bill():
    apple_quantity.set(0)
    total_label.config(text="Total Amount: Rs 0")

# Buttons
reset_button = tk.Button(window, text="Reset", font=("Helvetica", 14), command=reset_bill)
reset_button.grid(row=5, column=1, padx=10, pady=10)



# Run the app
window.mainloop()
