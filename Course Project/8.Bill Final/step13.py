import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Grid Layout Example")

# Example 1: Basic Grid Layout
label1 = tk.Label(root, text="Label 1", bg="lightblue", borderwidth=2, relief="solid")
label1.grid(row=0, column=0, padx=10, pady=10)

label2 = tk.Label(root, text="Label 2", bg="lightgreen", borderwidth=2, relief="solid")
label2.grid(row=0, column=1, padx=10, pady=10)

label3 = tk.Label(root, text="Label 3", bg="lightcoral", borderwidth=2, relief="solid")
label3.grid(row=1, column=0, padx=10, pady=10)

label4 = tk.Label(root, text="Label 4", bg="lightyellow", borderwidth=2, relief="solid")
label4.grid(row=1, column=1, padx=10, pady=10)

# Example 2: Borders with padx, pady, and sticky
label5 = tk.Label(root, text="Label 5 (Sticky)", bg="lightpink", borderwidth=2, relief="solid")
label5.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")  # Sticky expands the widget

label6 = tk.Label(root, text="Label 6 (No Sticky)", bg="lightcyan", borderwidth=2, relief="solid")
label6.grid(row=2, column=1, padx=10, pady=10)  # No sticky (default center alignment)

# Example 3: Rowspan (widget spanning multiple rows)
label7 = tk.Label(root, text="Label 7 (Rowspan=2)", bg="lightgray", borderwidth=2, relief="solid")
label7.grid(row=0, column=2, rowspan=2, padx=10, pady=10, sticky="nsew")  # Spans 2 rows

# Example 4: Columnspan (widget spanning multiple columns)
label8 = tk.Label(root, text="Label 8 (Columnspan=2)", bg="lightsalmon", borderwidth=2, relief="solid")
label8.grid(row=3, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")  # Spans 2 columns

# Run the application
root.mainloop()