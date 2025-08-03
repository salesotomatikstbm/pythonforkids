print("Welcome to the Volume Converter!")

def liters_to_gallons(liters):
    result = liters * 0.264172  
    return result

def gallons_to_liters(gallons):
    result = gallons / 0.264172  
    return result

print("Do you want to:")
print("1. Convert Liters to Gallons")
print("2. Convert Gallons to Liters")

choice = input("Enter 1 or 2: ")

if choice == '1':
    liters = float(input("Enter volume in liters: "))
    result = liters_to_gallons(liters)
    print(f"{result} gallons")
elif choice == '2':
    gallons = float(input("Enter volume in gallons: "))
    result = gallons_to_liters(gallons)
    print(f"{result} liters")
else:
    print("Invalid choice!")
