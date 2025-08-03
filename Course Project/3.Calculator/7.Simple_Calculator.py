print("Welcome to the Simple Calculator!")
print("\nChoose an operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = input("Enter your choice (1/2/3/4): ")
 
a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
if choice == '1':
    c=a+b
    print(f"The sum is: {c}")
elif choice == '2':
    c=a-b
    print(f"The difference is: {c}")
elif choice == '3':
    c=a*b
    print(f"The product is: {c}")
elif choice == '4':
    
    if b != 0:
        c=a/b
        print(f"The quotient is: {c}")
    else:
        print("Error! Cannot divide by zero.")
else:
    print("Invalid choice!")
