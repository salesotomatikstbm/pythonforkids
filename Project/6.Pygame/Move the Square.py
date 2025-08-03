import pygame

pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
SQUARE_SIZE = 50
SQUARE_COLOR = BLACK
SQUARE_SPEED = 5

# Set up the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Move the Square")

# Create square
square = pygame.Rect(WIDTH // 2 - SQUARE_SIZE // 2, HEIGHT // 2 - SQUARE_SIZE // 2, SQUARE_SIZE, SQUARE_SIZE)

clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Handle square movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        square.x -= SQUARE_SPEED
    if keys[pygame.K_RIGHT]:
        square.x += SQUARE_SPEED
    if keys[pygame.K_UP]:
        square.y -= SQUARE_SPEED
    if keys[pygame.K_DOWN]:
        square.y += SQUARE_SPEED

    # Ensure square stays within screen bounds
    square.x = max(0, min(WIDTH - SQUARE_SIZE, square.x))
    square.y = max(0, min(HEIGHT - SQUARE_SIZE, square.y))

    # Clear screen
    screen.fill(WHITE)

    # Draw square
    pygame.draw.rect(screen, SQUARE_COLOR, square)

    # Update display
    pygame.display.flip()

    # Frame rate
    clock.tick(30)

pygame.quit()
