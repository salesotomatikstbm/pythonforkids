import turtle

# Create a turtle object
t = turtle.Turtle()

# Set up the screen size and title
turtle.screensize(1100, 1100)
turtle.title("National Flag of India")

# Lift the pen to move to starting position without drawing
t.up()

# Set pen thickness
t.pensize(4)

# Move to the bottom of the screen to start drawing the flag
t.goto(0, -300)
t.down()  # Pen down to start drawing
t.goto(0, 400)  # Move upwards

# Keep the window open
turtle.done()
