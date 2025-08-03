import pygame
import sys


pygame.init()

screen_width = 800  # Set screen size
screen_height = 600  # Set screen size
screen = pygame.display.set_mode((screen_width, screen_height))  # Create window
pygame.display.set_caption("Python Game")  # Set window title


# Define colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED   = (255, 0, 0)

# Fill screen with background color
screen.fill(BLACK)

# Define your Object

# Ball properties
ball_radius = 20
ball_x = screen_width // 2  # Center of screen (X-axis)
ball_y = screen_height // 2  # Center of screen (Y-axis)
#ball_speed_x = 5  # Ball speed (X direction)
ball_speed_y = 5  # Ball speed (Y direction)

# Main game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Render your game

    """
    ball_x = ball_x+ball_speed_x

    if(ball_x >= screen_width):
      ball_speed_x = -5;
    

    if(ball_x <= 0):
      ball_speed_x = 5;
    
    """

    ball_y = ball_y + ball_speed_y

    if(ball_y >= screen_height):
      ball_speed_y = -5;
    
    if(ball_y <= 0):
      ball_speed_y = 5;

    # Fill screen with background color
    screen.fill(BLACK)

    # Draw the ball (moving)
    pygame.draw.circle(screen, RED, (ball_x, ball_y), ball_radius)

    # Update the display
    pygame.display.flip()

    # Control frame rate (smooth movement)
    pygame.time.Clock().tick(60)

# Quit Pygame
pygame.quit()
sys.exit()