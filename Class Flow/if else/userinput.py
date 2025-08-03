# Ask user to enter the weather
weather = input("What is the weather today? (rainy/sunny/windy): ")

# Use if-elif-else to decide
if weather == "rainy":
    print("Take an umbrella!")
elif weather == "sunny":
    print("Wear sunglasses!")
else:
    print("Wear a jacket!")
