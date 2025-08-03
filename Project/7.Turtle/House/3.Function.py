import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("lightblue")  # Set background color

# Create a turtle object
pen = turtle.Turtle()
pen.speed(3)  # Set turtle speed to normal

# Function to draw a square
def draw_square():
    for _ in range(4):
        pen.forward(100)   # Move forward by 100 units
        pen.left(90)       # Turn left by 90 degrees

# Call the function to draw a square
draw_square()

# Keep the window open
pen.hideturtle()
screen.mainloop()
