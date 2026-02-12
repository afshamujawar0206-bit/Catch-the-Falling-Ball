import pygame
import random
import time

pygame.init()

# Screen
WIDTH, HEIGHT = 700, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Falling Ball")

# Colors
BLACK = (10, 10, 25)
WHITE = (255, 255, 255)
RED = (255, 80, 80)
BLUE = (80, 150, 255)
GREEN = (50, 200, 120)
YELLOW = (255, 215, 0)

clock = pygame.time.Clock()

# Basket
basket_width = 120
basket_height = 18
basket_x = WIDTH // 2 - basket_width // 2
basket_y = HEIGHT - 60
basket_speed = 9

# Ball
ball_radius = 12
ball_speed = 4
ball_x = random.randint(30, WIDTH - 30)
ball_y = 0

# Stars
stars = [[random.randint(0, WIDTH), random.randint(0, HEIGHT)] for _ in range(60)]

# Game variables
score = 0
lives = 3
game_time = 120  # LONG TIMER (2 minutes)
start_time = time.time()
game_over = False

# Fonts
font = pygame.font.SysFont("consolas", 24)
big_font = pygame.font.SysFont("consolas", 50)

# 🔁 Restart function
def restart_game():
    global score, lives, start_time, game_over, ball_x, ball_y
    score = 0
    lives = 3
    start_time = time.time()
    game_over = False
    ball_y = 0
    ball_x = random.randint(30, WIDTH - 30)

# Game Loop
running = True
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Restart when game over
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                restart_game()

    # Star animation
    for star in stars:
        pygame.draw.circle(screen, WHITE, star, 2)
        star[1] += 1
        if star[1] > HEIGHT:
            star[0] = random.randint(0, WIDTH)
            star[1] = 0

    if not game_over:
        # Timer
        elapsed_time = int(time.time() - start_time)
        remaining_time = game_time - elapsed_time
        if remaining_time <= 0 or lives == 0:
            game_over = True

        # Basket movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and basket_x > 0:
            basket_x -= basket_speed
        if keys[pygame.K_RIGHT] and basket_x < WIDTH - basket_width:
            basket_x += basket_speed

        # Ball movement
        ball_y += ball_speed

        # Collision
        if (basket_y < ball_y + ball_radius < basket_y + basket_height and
                basket_x < ball_x < basket_x + basket_width):
            score += 1
            ball_y = 0
            ball_x = random.randint(30, WIDTH - 30)

        # Miss
        if ball_y > HEIGHT:
            lives -= 1
            ball_y = 0
            ball_x = random.randint(30, WIDTH - 30)

        # Ground
        pygame.draw.rect(screen, GREEN, (0, basket_y + basket_height, WIDTH, 5))

        # Basket
        pygame.draw.rect(
            screen, BLUE,
            (basket_x, basket_y, basket_width, basket_height),
            border_radius=6
        )

        # Ball
        pygame.draw.circle(screen, YELLOW, (ball_x, ball_y), ball_radius)

        # HUD
        screen.blit(font.render(f"Score: {score}", True, WHITE), (20, 15))
        screen.blit(font.render(f"Lives: {lives}", True, WHITE), (20, 45))
        screen.blit(font.render(f"Time: {remaining_time}", True, WHITE),
                    (WIDTH - 150, 15))

    else:
        # Game Over screen
        over_text = big_font.render("GAME OVER", True, RED)
        final_score = font.render(f"Final Score: {score}", True, WHITE)
        restart_text = font.render("Press R to Restart", True, WHITE)

        screen.blit(over_text, (WIDTH // 2 - 140, HEIGHT // 2 - 60))
        screen.blit(final_score, (WIDTH // 2 - 90, HEIGHT // 2))
        screen.blit(restart_text, (WIDTH // 2 - 110, HEIGHT // 2 + 35))

    pygame.display.update()
    clock.tick(60)

pygame.quit()

