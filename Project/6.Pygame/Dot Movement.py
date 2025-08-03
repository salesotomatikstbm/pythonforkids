import pygame

pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
DOT_SIZE = 20
DOT_COLOR = BLACK
DOT_SPEED = 5

# Set up the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dot Movement")

# Create dot
dot = pygame.Rect(WIDTH // 2 - DOT_SIZE // 2, HEIGHT // 2 - DOT_SIZE // 2, DOT_SIZE, DOT_SIZE)

clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Handle dot movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        dot.x -= DOT_SPEED
    if keys[pygame.K_RIGHT]:
        dot.x += DOT_SPEED
    if keys[pygame.K_UP]:
        dot.y -= DOT_SPEED
    if keys[pygame.K_DOWN]:
        dot.y += DOT_SPEED

    # Ensure dot stays within screen bounds
    dot.x = max(0, min(WIDTH - DOT_SIZE, dot.x))
    dot.y = max(0, min(HEIGHT - DOT_SIZE, dot.y))

    # Clear screen
    screen.fill(WHITE)

    # Draw dot
    pygame.draw.ellipse(screen, DOT_COLOR, dot)

    # Update display
    pygame.display.flip()

    # Frame rate
    clock.tick(30)

pygame.quit()
