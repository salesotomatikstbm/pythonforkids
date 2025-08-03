# T7 : List of Tuples

fruits = [
    {"name": "Apple", "price_per_kg": 300, "quantity": 2},
    {"name": "Banana", "price_per_kg": 80, "quantity": 5},
    {"name": "Cherry", "price_per_kg": 200, "quantity": 3}
]


def calculate_cost(price, quantity):
    total = price * quantity
    return total


def calculate_cost_with_discount(total):
    if(total > 2000):
        total = total - 200
    elif(total > 1000):
        total = total - 100
    return total

for fruit in fruits:
    fruit_name = fruit['name']
    price_per_kg = fruit['price_per_kg']
    quantity = fruit['quantity']
    print(f"Fruit Name: {fruit_name}")
    print(f"Price per Kg: Rs {price_per_kg}")
    print(f"Quantity: {quantity}")

    total_cost = calculate_cost(price_per_kg, quantity)
    print(f"Total Cost : Rs {total_cost}")

    total_cost_after_discount = calculate_cost_with_discount(total_cost)
    print(f"Total Cost after discount : Rs {total_cost_after_discount}")
    
    print(f"Fruit Name: {fruit_name}, Price per Kg: Rs {price_per_kg}, Quantity: {quantity}, Total Cost: Rs {total_cost}, Total Cost after discount : Rs {total_cost_after_discount}")



