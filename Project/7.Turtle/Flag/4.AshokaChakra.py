import turtle

# Create a turtle object
t = turtle.Turtle()

# Move the turtle to the center of the white stripe
t.up()
t.goto(0, 300)
t.forward(200)  # Move to the middle of the flag
t.down()

# Draw the Ashoka Chakra (blue circle with spokes)
t.color("blue")
t.circle(-50)  # Draw a circle with radius 50 (negative for clockwise)

# Draw 24 spokes of the Ashoka Chakra
t.setheading(270)  # Set turtle to face downwards
t.forward(50)  # Move to the center of the circle
t.setheading(0)  # Reset direction to the right

for i in range(24):
    t.forward(45)  # Draw a spoke
    t.backward(45)  # Move back to the center
    t.left(15)  # Turn left by 15 degrees (360/24 = 15 degrees)

# Keep the window open
turtle.done()
