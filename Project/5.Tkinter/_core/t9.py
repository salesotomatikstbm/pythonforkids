# T7 : Tuple

fruit = {
    "name": "Apple",
    "price_per_kg": 300,
    "quantity": 2
}
fruit_name = fruit['name']
price_per_kg = fruit['price_per_kg']
quantity = fruit['quantity']

print("Fruit Name:", fruit_name)
print("Price per Kg: Rs", price_per_kg)
print("Quantity:", quantity)

def calculate_cost(price, quantity):
    total = price * quantity
    return total

total_cost = calculate_cost(price_per_kg, quantity)

print(f"Total Cost : Rs {total_cost}")

def calculate_cost_with_discount(total):
    if(total > 2000):
        total = total - 200
    elif(total > 1000):
        total = total - 100
    return total


total_cost_after_discount = calculate_cost_with_discount(total_cost)

print(f"Total Cost after discount : Rs {total_cost_after_discount}")

print(f"Fruit Name: {fruit_name}, Price per Kg: Rs {price_per_kg}, Quantity: {quantity}, Total Cost: Rs {total_cost}, Total Cost after discount : Rs {total_cost_after_discount}")