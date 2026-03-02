import pygame
import random
import time

# Initialize Pygame
pygame.init()

# Set up the game window
width = 600
height = 400
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Game variables
block_size = 20
snake_speed = 15

# Initialize clock
clock = pygame.time.Clock()

# Font for score display
font = pygame.font.SysFont(None, 40)

def display_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    window.blit(text, [10, 10])

def draw_snake(snake_list):
    for block in snake_list:
        pygame.draw.rect(window, GREEN, [block[0], block[1], block_size, block_size])

def game_loop():
    game_over = False
    game_close = False

    # Initial snake position and movement
    x = width // 2
    y = height // 2
    x_change = 0
    y_change = 0

    snake_list = []
    snake_length = 1

    # Generate initial food position
    food_x = round(random.randrange(0, width - block_size) / block_size) * block_size
    food_y = round(random.randrange(0, height - block_size) / block_size) * block_size

    while not game_over:
        while game_close:
            window.fill(BLACK)
            game_over_text = font.render("Game Over! Press Q-Quit or C-Play Again", True, RED)
            window.blit(game_over_text, [width//6, height//3])
            display_score(snake_length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change != block_size:
                    x_change = -block_size
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change != -block_size:
                    x_change = block_size
                    y_change = 0
                elif event.key == pygame.K_UP and y_change != block_size:
                    y_change = -block_size
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change != -block_size:
                    y_change = block_size
                    x_change = 0

        # Check boundary collision
        if x >= width or x < 0 or y >= height or y < 0:
            game_close = True

        # Update snake position
        x += x_change
        y += y_change

        window.fill(BLACK)
        pygame.draw.rect(window, RED, [food_x, food_y, block_size, block_size])

        snake_head = [x, y]
        snake_list.append(snake_head)

        if len(snake_list) > snake_length:
            del snake_list[0]

        # Check self collision
        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        draw_snake(snake_list)
        display_score(snake_length - 1)

        pygame.display.update()

        # Food collision detection
        if x == food_x and y == food_y:
            food_x = round(random.randrange(0, width - block_size) / block_size) * block_size
            food_y = round(random.randrange(0, height - block_size) / block_size) * block_size
            snake_length += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

# Start the game
game_loop()