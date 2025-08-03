import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
PADDLE_WIDTH, PADDLE_HEIGHT = 100, 20
BALL_SIZE = 20
FPS = 30
PADDLE_SPEED = 10
BALL_SPEED = 5

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Moving Ball")

paddle = pygame.Rect(WIDTH // 2 - PADDLE_WIDTH // 2, HEIGHT - PADDLE_HEIGHT - 10, PADDLE_WIDTH, PADDLE_HEIGHT)
ball = pygame.Rect(random.randint(0, WIDTH - BALL_SIZE), random.randint(0, HEIGHT - BALL_SIZE), BALL_SIZE, BALL_SIZE)
ball_dx, ball_dy = BALL_SPEED, BALL_SPEED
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
        paddle.x -= PADDLE_SPEED
    if keys[pygame.K_RIGHT]:
        paddle.x += PADDLE_SPEED

    paddle.x = max(0, min(WIDTH - PADDLE_WIDTH, paddle.x))

    ball.x += ball_dx
    ball.y += ball_dy

    if ball.x <= 0 or ball.x >= WIDTH - BALL_SIZE:
        ball_dx = -ball_dx
    if ball.y <= 0 or ball.y >= HEIGHT - BALL_SIZE:
        ball_dy = -ball_dy

    if ball.colliderect(paddle):
        score += 1
        ball.x = random.randint(0, WIDTH - BALL_SIZE)
        ball.y = random.randint(0, HEIGHT - BALL_SIZE)
        ball_dx, ball_dy = BALL_SPEED, BALL_SPEED

    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, paddle)
    pygame.draw.ellipse(screen, BLACK, ball)
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
