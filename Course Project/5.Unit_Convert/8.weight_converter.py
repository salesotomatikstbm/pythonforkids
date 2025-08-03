print("Welcome to the Weight Converter!")

def kg_to_lb(kilograms):
    result = kilograms * 2.20462  
    return result

def lb_to_kg(pounds):
    result = pounds / 2.20462  
    return result

print("Do you want to:")
print("1. Convert Kilograms to Pounds")
print("2. Convert Pounds to Kilograms")

choice = input("Enter 1 or 2: ")

if choice == '1':
    kilograms = float(input("Enter weight in kilograms: "))
    result = kg_to_lb(kilograms)
    print(f"{result} lbs")
elif choice == '2':
    pounds = float(input("Enter weight in pounds: "))
    result = lb_to_kg(pounds)
    print(f"{result} kg")
else:
    print("Invalid choice!")
