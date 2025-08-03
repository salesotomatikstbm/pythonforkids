import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("lightblue")  # Set background color

# Create a turtle object
pen = turtle.Turtle()
pen.speed(3)  # Set turtle speed to normal

# Function to draw a square
def draw_square(size):
    for _ in range(4):
        pen.forward(size)   # Move forward by the size
        pen.left(90)        # Turn left by 90 degrees

# Move the turtle to starting position without drawing
pen.penup()
pen.goto(-100, -100)  # Set the turtle's starting position
pen.pendown()

# Draw the square
draw_square(200)

# Keep the window open
pen.hideturtle()
screen.mainloop()
