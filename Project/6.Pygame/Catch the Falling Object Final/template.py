import pygame

# Initialize pygame
pygame.init()

# Set up the screen
screen = pygame.display.set_mode((600, 400))

# Set up colors
WHITE = (255, 255, 255)

# Game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Fill the screen with white
    screen.fill(WHITE)

    # Update the display
    pygame.display.flip()

    # Set the frame rate
    pygame.time.Clock().tick(60)

# Quit pygame
pygame.quit()
