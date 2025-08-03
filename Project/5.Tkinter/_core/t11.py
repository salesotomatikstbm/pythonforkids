name = input("Enter your name: ")
print(f"Hello, {name}!")

age = int(input("Enter your age: "))
print(f"You are {age} years old.")

height = float(input("Enter your height in meters: "))
print(f"Your height is {height} meters.")



while True:
    try:
        age = int(input("Enter your age: "))
        if age < 0:  # Additional check for negative numbers
            print("Age cannot be negative. Please enter a valid age.")
        else:
            break  # Exit the loop if input is valid
    except ValueError:
        print("Invalid input. Please enter a valid number for your age.")

print(f"Your age is {age}.")