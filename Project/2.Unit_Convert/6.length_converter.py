print("Welcome to the Length Converter!")

def m_to_ft(meters):
    result = meters * 3.28084  
    return result

def ft_to_m(feet):
    result = feet / 3.28084  
    return result

print("Do you want to:")
print("1. Change Meters to Feet")
print("2. Change Feet to Meters")

choice = input("Enter 1 or 2: ")

if choice == '1':
    meters = float(input("Enter length in meters: "))
    result = m_to_ft(meters)
    print(f"{result} ft")
elif choice == '2':
    feet = float(input("Enter length in feet: "))
    result = ft_to_m(feet)
    print(f"{result} m")
else:
    print("Invalid choice!")
