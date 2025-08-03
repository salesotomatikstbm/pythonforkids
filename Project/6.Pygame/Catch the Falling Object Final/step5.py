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
BLACK = (0, 0, 0)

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

# Score
score = 0
font = pygame.font.SysFont(None, 36)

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

    # Check for collision with the basket
    if (ball_x + ball_radius > basket_x and ball_x + ball_radius < basket_x + basket_width and
            ball_y + ball_radius > basket_y):
        score += 1  # Increase the score
        ball_y = -ball_radius  # Reset the ball to the top
        ball_x = random.randint(0, 600 - ball_radius * 2)  # Randomize its horizontal position

    # Reset the ball if it falls below the screen
    if ball_y > 400:
        ball_y = -ball_radius  # Reset the ball to the top
        ball_x = random.randint(0, 600 - ball_radius * 2)  # Randomize its horizontal position

    # Fill the screen with white
    screen.fill(WHITE)

    # Draw the falling ball
    pygame.draw.circle(screen, RED, (ball_x + ball_radius, ball_y + ball_radius), ball_radius)

    # Draw the basket (player)
    pygame.draw.rect(screen, GREEN, (basket_x, basket_y, basket_width, basket_height))

    # Display the score
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # Update the display
    pygame.display.flip()

    # Set the frame rate
    pygame.time.Clock().tick(60)

# Quit pygame
pygame.quit()
