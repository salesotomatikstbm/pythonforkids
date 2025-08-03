import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BASKET_WIDTH, BASKET_HEIGHT = 100, 20
OBJECT_SIZE = 20
FPS = 30
BASKET_SPEED = 10
FALL_SPEED = 5

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Falling Objects")

basket = pygame.Rect(WIDTH // 2 - BASKET_WIDTH // 2, HEIGHT - BASKET_HEIGHT - 10, BASKET_WIDTH, BASKET_HEIGHT)
falling_object = pygame.Rect(random.randint(0, WIDTH - OBJECT_SIZE), 0, OBJECT_SIZE, OBJECT_SIZE)
score = 0
font = pygame.font.Font(None, 36)

clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        basket.x -= BASKET_SPEED
    if keys[pygame.K_RIGHT]:
        basket.x += BASKET_SPEED

    basket.x = max(0, min(WIDTH - BASKET_WIDTH, basket.x))

    falling_object.y += FALL_SPEED
    if falling_object.y > HEIGHT:
        falling_object.x = random.randint(0, WIDTH - OBJECT_SIZE)
        falling_object.y = 0

    if falling_object.colliderect(basket):
        score += 1
        falling_object.x = random.randint(0, WIDTH - OBJECT_SIZE)
        falling_object.y = 0

    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, falling_object)
    pygame.draw.rect(screen, BLACK, basket)
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
