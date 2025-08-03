import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("lightblue")  # Set background color

# Create a turtle object
pen = turtle.Turtle()
pen.speed(3)  # Set turtle speed to normal

# Use a loop to draw 5 dots
for _ in range(5):
    pen.dot(20)      # Draw a dot with size 20
    pen.penup()      # Lift the pen to move without drawing
    pen.forward(50)  # Move the turtle forward by 50 units
    pen.pendown()    # Put the pen down to draw the next dot

# Keep the window open
pen.hideturtle()
screen.mainloop()
