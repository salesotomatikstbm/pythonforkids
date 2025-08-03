try:
 
    number = int(input("Enter a number: "))
    print(f"You entered: {number}")

except ValueError:
    
    print("Error: Please enter a valid number.")
