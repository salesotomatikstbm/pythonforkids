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

# Set up font
font = pygame.font.Font(None, 74)  # Default font, size 74

# Define the name to display
name = "Your Name"

# Render the name
name_text = font.render(name, True, WHITE)

# Get the rectangle for the text and center it
text_rect = name_text.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))


# Main game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Render your game

    # Clear the screen
    screen.fill(BLACK)

    # Draw the name on the screen
    screen.blit(name_text, text_rect)

    # Update the display
    pygame.display.flip()
    
    # Control frame rate (smooth movement)
    pygame.time.Clock().tick(60)

# Quit Pygame
pygame.quit()
sys.exit()