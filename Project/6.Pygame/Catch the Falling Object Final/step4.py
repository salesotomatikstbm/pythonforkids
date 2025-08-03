import pygame
import random

# Initialize pygame
pygame.init()

# Set up the screen
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Falling Ball and Basket")

# Set up colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Ball settings
ball_radius = 20
ball_x = random.randint(0, 600 - ball_radius * 2)  # Random starting position for the ball
ball_y = -ball_radius  # Start above the screen
ball_speed = 5

# Basket settings
basket_width = 100
basket_height = 20
basket_x = (600 - basket_width) // 2  # Start at the center
basket_y = 380  # Near the bottom of the screen
basket_speed = 10

# Game loop
running = True

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Get the state of the keyboard
    keys = pygame.key.get_pressed()

    # Move the basket left or right
    if keys[pygame.K_LEFT] and basket_x > 0:
        basket_x -= basket_speed
    if keys[pygame.K_RIGHT] and basket_x < 600 - basket_width:
        basket_x += basket_speed

    # Move the ball downwards
    ball_y += ball_speed
    if ball_y > 400:
        ball_y = -ball_radius  # Reset the ball to the top
        ball_x = random.randint(0, 600 - ball_radius * 2)  # Randomize its horizontal position

    # Fill the screen with white
    screen.fill(WHITE)

    # Draw the falling ball
    pygame.draw.circle(screen, RED, (ball_x + ball_radius, ball_y + ball_radius), ball_radius)

    # Draw the basket (player)
    pygame.draw.rect(screen, GREEN, (basket_x, basket_y, basket_width, basket_height))

    # Update the display
    pygame.display.flip()

    # Set the frame rate
    pygame.time.Clock().tick(60)

# Quit pygame
pygame.quit()
