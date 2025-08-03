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
        pen.forward(size)
        pen.left(90)

# Function to draw a triangle (roof)
def draw_triangle(size):
    for _ in range(3):
        pen.forward(size)
        pen.left(120)

# Function to draw a rectangle (door)
def draw_rectangle(width, height):
    for _ in range(2):
        pen.forward(width)
        pen.left(90)
        pen.forward(height)
        pen.left(90)

# Move the turtle to starting position
pen.penup()
pen.goto(-100, -100)
pen.pendown()

# Draw the square (base of the house)
draw_square(200)

# Move to the position for the roof
pen.penup()
pen.goto(-100, 100)
pen.pendown()

# Draw the roof (triangle)
draw_triangle(200)

# Move to the position for the door
pen.penup()
pen.goto(-40, -100)
pen.pendown()

# Draw the door (rectangle)
draw_rectangle(80, 120)

# Draw the left window
pen.penup()
pen.goto(-80, 0)
pen.pendown()
draw_square(50)

# Draw the right window
pen.penup()
pen.goto(30, 0)
pen.pendown()
draw_square(50)

# Keep the window open
pen.hideturtle()
screen.mainloop()
