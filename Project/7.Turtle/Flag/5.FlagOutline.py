import turtle

# Create a turtle object
t = turtle.Turtle()

# Draw the outline of the white stripe and the flag
t.up()
t.goto(0, 200)  # Adjust the position to the bottom of the white stripe
t.down()

# Draw the rectangle outline
t.color("black")
t.setheading(0)  # Face right
t.forward(200)
t.right(90)
t.forward(100)
t.right(90)
t.forward(400)
t.right(90)
t.forward(100)
t.right(90)

# Keep the window open
turtle.done()
