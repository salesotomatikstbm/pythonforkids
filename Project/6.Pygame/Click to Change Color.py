import pygame
import random

pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 30

# Set up the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Click to Change Color")

def get_random_color():
    return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

background_color = get_random_color()

clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            background_color = get_random_color()

    # Clear screen with the current background color
    screen.fill(background_color)

    # Update display
    pygame.display.flip()

    # Frame rate
    clock.tick(FPS)

pygame.quit()
