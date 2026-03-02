import pygame
import random
import math

# Initialize pygame
pygame.init()

# ==========================
# Screen Configuration
# ==========================
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invaders by ChatGPT")

# Colors (R, G, B)
WHITE = (255, 255, 255)
PLAYER_COLOR = (0, 255, 0)  # Green
ENEMY_COLOR = (255, 0, 0)  # Red
BULLET_COLOR = (255, 255, 0)  # Yellow
BACKGROUND_COLOR = (0, 0, 0)  # Black
TEXT_COLOR = (255, 255, 255)  # White

# ==========================
# Player Configuration
# ==========================
player_width = 50
player_height = 30
player_x = SCREEN_WIDTH / 2 - player_width / 2
player_y = SCREEN_HEIGHT - player_height - 10
player_x_change = 0
player_speed = 5

# ==========================
# Enemy Configuration
# ==========================
enemy_width = 40
enemy_height = 30
enemy_speed_initial = 1
enemy_speed_increment = 0.5
num_of_enemies_initial = 5

enemies = []
for _ in range(num_of_enemies_initial):
    enemy = {
        "x": random.randint(0, SCREEN_WIDTH - enemy_width),
        "y": random.randint(50, 150),
        "x_change": enemy_speed_initial,
        "y_change": 40,
    }
    enemies.append(enemy)

# ==========================
# Bullet Configuration
# ==========================
bullet_width = 5
bullet_height = 10
bullet_speed = 7
bullet_state = "ready"  # "ready" - not visible, "fire" - moving

bullet_x = 0
bullet_y = player_y

# ==========================
# Score and Level Configuration
# ==========================
score_value = 0
font = pygame.font.Font(None, 32)
level = 1
max_level = 3

# Game Over Font
over_font = pygame.font.Font(None, 64)

# ==========================
# Functions
# ==========================


def show_score(x, y):
    score = font.render(f"Score: {score_value}", True, TEXT_COLOR)
    screen.blit(score, (x, y))


def show_level(x, y):
    level_text = font.render(f"Level: {level}", True, TEXT_COLOR)
    screen.blit(level_text, (x, y + 30))


def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 0, 0))
    screen.blit(
        over_text,
        (
            SCREEN_WIDTH / 2 - over_text.get_width() / 2,
            SCREEN_HEIGHT / 2 - over_text.get_height() / 2,
        ),
    )


def player_draw(x, y):
    pygame.draw.rect(screen, PLAYER_COLOR, (x, y, player_width, player_height))


def enemy_draw(enemy):
    pygame.draw.rect(
        screen, ENEMY_COLOR, (enemy["x"], enemy["y"], enemy_width, enemy_height)
    )


def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    pygame.draw.rect(
        screen,
        BULLET_COLOR,
        (x + player_width / 2 - bullet_width / 2, y, bullet_width, bullet_height),
    )


def is_collision(enemy, bullet_x, bullet_y):
    # Simple collision detection
    if (bullet_x >= enemy["x"] and bullet_x <= enemy["x"] + enemy_width) and (
        bullet_y <= enemy["y"] + enemy_height and bullet_y >= enemy["y"]
    ):
        return True
    return False


# ==========================
# Main Game Loop
# ==========================
running = True
game_over = False

while running:
    # Fill the background
    screen.fill(BACKGROUND_COLOR)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Key pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_x_change = -player_speed
            if event.key == pygame.K_RIGHT:
                player_x_change = player_speed
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bullet_x = player_x
                    bullet_y = player_y
                    fire_bullet(bullet_x, bullet_y)

        # Key released
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                player_x_change = 0

    if not game_over:
        # Update player position
        player_x += player_x_change
        # Boundary checking for player
        if player_x <= 0:
            player_x = 0
        elif player_x >= SCREEN_WIDTH - player_width:
            player_x = SCREEN_WIDTH - player_width

        # Update enemies
        for enemy in enemies:
            enemy["x"] += enemy["x_change"]
            # Change direction and move down
            if enemy["x"] <= 0:
                enemy["x_change"] = (
                    enemy_speed_initial + (level - 1) * enemy_speed_increment
                )
                enemy["y"] += enemy["y_change"]
            elif enemy["x"] >= SCREEN_WIDTH - enemy_width:
                enemy["x_change"] = -(
                    enemy_speed_initial + (level - 1) * enemy_speed_increment
                )
                enemy["y"] += enemy["y_change"]

            # Collision detection
            if is_collision(
                enemy, bullet_x + player_width / 2 - bullet_width / 2, bullet_y
            ):
                score_value += 1
                bullet_state = "ready"
                bullet_y = player_y
                # Reset enemy position
                enemy["x"] = random.randint(0, SCREEN_WIDTH - enemy_width)
                enemy["y"] = random.randint(50, 150)

            # Game Over if enemy reaches player level
            if enemy["y"] + enemy_height >= player_y:
                game_over = True
                break

        # Update bullet
        if bullet_state == "fire":
            fire_bullet(bullet_x, bullet_y)
            bullet_y -= bullet_speed
            if bullet_y < 0:
                bullet_state = "ready"

        # Level progression
        if score_value >= len(enemies) * level and level < max_level:
            level += 1
            # Increase number of enemies
            additional_enemies = 2
            for _ in range(additional_enemies):
                new_enemy = {
                    "x": random.randint(0, SCREEN_WIDTH - enemy_width),
                    "y": random.randint(50, 150),
                    "x_change": enemy_speed_initial
                    + (level - 1) * enemy_speed_increment,
                    "y_change": 40,
                }
                enemies.append(new_enemy)
            pygame.time.delay(1000)  # Brief pause before next level

        # Draw player
        player_draw(player_x, player_y)

        # Draw enemies
        for enemy in enemies:
            enemy_draw(enemy)

        # Show score and level
        show_score(10, 10)
        show_level(10, 10)

    else:
        game_over_text()

    # Update the display
    pygame.display.update()

    # add a delay
    pygame.time.delay(7)

# Quit pygame
pygame.quit()
