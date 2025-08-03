candies = 6

while True:
    candies -= 1
    
    if candies == 3:
        print("Maya skips eating this candy.")
        continue  # Skip this candy, don't print the usual message

    if candies == 0:
        break  # Stop when no candies are left

    print("Maya eats a candy. Candies left:", candies)
