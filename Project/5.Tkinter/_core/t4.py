# T4 : Calculate Cost with function parameters
fruit_name = "Apple"
price_per_kg = 300
quantity = 2

print("Fruit Name:", fruit_name)
print("Price per Kg: Rs", price_per_kg)
print("Quantity:", quantity)

def calculate_cost(price, quantity):
    total = price * quantity
    return total

total_cost = calculate_cost(price_per_kg, quantity)

print(f"Total Cost : Rs {total_cost}")