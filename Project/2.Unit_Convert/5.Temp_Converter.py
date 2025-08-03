print("Welcome to the Temperature Converter!")

def c_to_f(celsius):
    result = (celsius * 9/5) + 32
    return result

def f_to_c(fahrenheit):
    result = (fahrenheit - 32) * 5/9
    return result

print("Do you want to:")
print("1. Change Celsius to Fahrenheit")
print("2. Change Fahrenheit to Celsius")

choice = input("Enter 1 or 2: ")

if choice == '1':
    cel = float(input("Enter temperature in Celsius: "))
    result = c_to_f(cel)
    print(f"{result}°F")
elif choice == '2':
    far = float(input("Enter temperature in Fahrenheit: "))
    result = f_to_c(far)
    print(f"{result}°C")
else:
    print("Invalid choice!")
