import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
OBJECT_SIZE = 50
FPS = 30
OBJECT_SPEED = 5

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Clicker Game")

object_rect = pygame.Rect(random.randint(0, WIDTH - OBJECT_SIZE), random.randint(0, HEIGHT - OBJECT_SIZE), OBJECT_SIZE, OBJECT_SIZE)
score = 0
font = pygame.font.Font(None, 36)

clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if object_rect.collidepoint(mouse_x, mouse_y):
                score += 1
                object_rect.x = random.randint(0, WIDTH - OBJECT_SIZE)
                object_rect.y = random.randint(0, HEIGHT - OBJECT_SIZE)

    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, object_rect)
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
