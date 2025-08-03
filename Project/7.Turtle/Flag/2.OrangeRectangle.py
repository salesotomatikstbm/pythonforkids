import turtle

# Create a turtle object
t = turtle.Turtle()

# Function to draw a rectangle
def rectangle(color):
    t.begin_fill()
    t.fillcolor(color)
    for i in range(2):
        t.forward(400)  # Draw the longer side (400 units)
        t.right(90)     # Turn right by 90 degrees
        t.forward(100)  # Draw the shorter side (100 units)
        t.right(90)     # Complete the rectangle
    t.end_fill()

# Draw the top orange rectangle
t.up()
t.goto(0, 300)  # Adjust the position for the orange rectangle
t.down()
rectangle("orange")

# Keep the window open
turtle.done()
