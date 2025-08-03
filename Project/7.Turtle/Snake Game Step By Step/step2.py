import turtle

# Setup screen
wn = turtle.Screen()
wn.title("Snake Game - Step 1")
wn.bgcolor("black")
wn.setup(width=600, height=600)

# Create Snake Head
head = turtle.Turtle()
head.shape("square")
head.color("white")
head.penup()  # No drawing when moving
head.goto(0, 0)  # Start at center
head.direction = "stop"  # Initially, no movement

# Keep window open
wn.mainloop()
