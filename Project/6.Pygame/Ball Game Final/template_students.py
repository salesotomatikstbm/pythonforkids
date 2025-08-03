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

# Main game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Render your game
    
    # Update the display
    pygame.display.flip()
    
    # Control frame rate (smooth movement)
    pygame.time.Clock().tick(60)

# Quit Pygame
pygame.quit()
sys.exit()