import pygame
import random

# Initialize Pygame
pygame.init()

# Game constants
WIDTH = 800
HEIGHT = 600
PLAYER_SPEED = 5
ENEMY_ROWS = 3
ENEMY_COLS = 8
COLORS = {
    "player": (0, 255, 0),
    "enemy1": (255, 0, 0),
    "enemy2": (255, 165, 0),
    "enemy3": (0, 0, 255),
    "bullet": (255, 255, 255),
    "bg": (0, 0, 0),
}


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 30))
        self.image.fill(COLORS["player"])
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT - 50))
        self.lives = 3

    def update(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += PLAYER_SPEED


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, level):
        super().__init__()
        self.level = level
        size = 30 + (level * 5)
        self.image = pygame.Surface((size, size))
        color = COLORS[f"enemy{min(level, 3)}"]
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = 2 + level


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, speed):
        super().__init__()
        self.image = pygame.Surface((5, 15))
        self.image.fill(COLORS["bullet"])
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = speed

    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0 or self.rect.top > HEIGHT:
            self.kill()


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Space Invaders")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.level = 1
        self.score = 0
        self.reset_game()

    def reset_game(self):
        self.player = Player()
        self.all_sprites = pygame.sprite.Group(self.player)
        self.enemies = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.create_enemies()
        self.enemy_direction = 1
        self.enemy_speed = 2
        self.shoot_delay = 1000 - (self.level * 200)
        self.last_shot = pygame.time.get_ticks()

    def create_enemies(self):
        spacing_x = 70
        spacing_y = 50
        for row in range(ENEMY_ROWS + self.level - 1):
            for col in range(ENEMY_COLS):
                x = 100 + col * spacing_x
                y = 50 + row * spacing_y
                enemy = Enemy(x, y, self.level)
                self.enemies.add(enemy)
                self.all_sprites.add(enemy)

    def run(self):
        running = True
        while running:
            self.clock.tick(60)
            keys = pygame.key.get_pressed()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        bullet = Bullet(
                            self.player.rect.centerx, self.player.rect.top, -10
                        )
                        self.all_sprites.add(bullet)
                        self.bullets.add(bullet)

            # Update
            self.player.update(keys)
            self.bullets.update()
            self.update_enemies()
            self.enemy_shoot()
            self.check_collisions()

            # Draw
            self.screen.fill(COLORS["bg"])
            self.all_sprites.draw(self.screen)
            self.draw_ui()
            pygame.display.flip()

            # Check game states
            if len(self.enemies) == 0:
                self.level += 1
                if self.level > 3:
                    self.show_game_over(win=True)
                    return
                else:
                    self.show_level_up()
                    self.reset_game()
            if self.player.lives <= 0:
                self.show_game_over()
                return

    def update_enemies(self):
        move_down = False
        for enemy in self.enemies:
            enemy.rect.x += self.enemy_speed * self.enemy_direction
            if enemy.rect.right >= WIDTH or enemy.rect.left <= 0:
                move_down = True

        if move_down:
            self.enemy_direction *= -1
            for enemy in self.enemies:
                enemy.rect.y += 20
                if enemy.rect.bottom >= HEIGHT - 100:
                    self.show_game_over()
                    return

    def enemy_shoot(self):
        now = pygame.time.get_ticks()
        if now - self.last_shot > self.shoot_delay and len(self.enemies) > 0:
            shooter = random.choice(list(self.enemies))
            bullet = Bullet(shooter.rect.centerx, shooter.rect.bottom, 5 + self.level)
            self.all_sprites.add(bullet)
            self.bullets.add(bullet)
            self.last_shot = now

    def check_collisions(self):
        # Player bullets hit enemies
        hits = pygame.sprite.groupcollide(self.enemies, self.bullets, True, True)
        for hit in hits:
            self.score += 100 * self.level

        # Enemy bullets hit player
        if pygame.sprite.spritecollide(self.player, self.bullets, True):
            self.player.lives -= 1

    def draw_ui(self):
        score_text = self.font.render(f"Score: {self.score}", True, COLORS["bullet"])
        lives_text = self.font.render(
            f"Lives: {self.player.lives}", True, COLORS["bullet"]
        )
        level_text = self.font.render(f"Level: {self.level}/3", True, COLORS["bullet"])
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(lives_text, (10, 40))
        self.screen.blit(level_text, (WIDTH - 120, 10))

    def show_level_up(self):
        self.screen.fill(COLORS["bg"])
        text = self.font.render(f"Level {self.level} Complete!", True, COLORS["bullet"])
        self.screen.blit(text, (WIDTH // 2 - 100, HEIGHT // 2))
        pygame.display.flip()
        pygame.time.wait(2000)

    def show_game_over(self, win=False):
        self.screen.fill(COLORS["bg"])
        text = "Congratulations! You won!" if win else "Game Over!"
        text_render = self.font.render(text, True, COLORS["bullet"])
        score_text = self.font.render(
            f"Final Score: {self.score}", True, COLORS["bullet"]
        )
        self.screen.blit(text_render, (WIDTH // 2 - 120, HEIGHT // 2 - 30))
        self.screen.blit(score_text, (WIDTH // 2 - 120, HEIGHT // 2 + 30))
        pygame.display.flip()
        pygame.time.wait(3000)


if __name__ == "__main__":
    game = Game()
    game.run()
    pygame.quit()
