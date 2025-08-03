import turtle
import random

# Setup screen
wn = turtle.Screen()
wn.title("Snake Game - Step 4")
wn.bgcolor("black")
wn.setup(width=600, height=600)

# Create Snake Head
head = turtle.Turtle()
head.shape("square")
head.color("white")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Create Food
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# Snake body segments
segments = []

# Move function
def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    if head.direction == "down":
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setx(head.xcor() - 20)
    if head.direction == "right":
        head.setx(head.xcor() + 20)

# Keyboard bindings
wn.listen()
wn.onkeypress(lambda: head.__setattr__('direction', 'up'), "Up")
wn.onkeypress(lambda: head.__setattr__('direction', 'down'), "Down")
wn.onkeypress(lambda: head.__setattr__('direction', 'left'), "Left")
wn.onkeypress(lambda: head.__setattr__('direction', 'right'), "Right")

# Main game loop
while True:
    wn.update()
    
    # Check for collision with food
    if head.distance(food) < 20:
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        food.goto(x, y)

        # Add new segment
        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)

    # Move the body segments
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)

    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

wn.mainloop()
