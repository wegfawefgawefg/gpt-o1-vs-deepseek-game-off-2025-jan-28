import pygame
import random
from enum import Enum
from collections import deque

# Game Constants
CELL_SIZE = 15
COLS, ROWS = 60, 40  # 900x600 play area
PANEL_WIDTH = 300
SCREEN_SIZE = (COLS * CELL_SIZE + PANEL_WIDTH, ROWS * CELL_SIZE)
FPS = 60

# Colors
COLORS = {
    "background": (25, 25, 30),
    "grid": (40, 40, 50),
    "player": (200, 220, 255),
    "text": (220, 220, 220),
    "wall": (80, 80, 100),
    "gold": (255, 215, 0),
    "meat": (200, 60, 40),
}


class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


class Entity:
    def __init__(self, x, y, char, color, name, description, behavior=None):
        self.x = x
        self.y = y
        self.char = char
        self.color = color
        self.name = name
        self.description = description
        self.behavior = behavior
        self.health = 100
        self.inventory = {}


class Player(Entity):
    def __init__(self):
        super().__init__(
            COLS // 2,
            ROWS // 2,
            "@",
            COLORS["player"],
            "The Chrono Exile",
            "Bearer of temporal shards",
        )
        self.health = 100
        self.gold = 0
        self.meat = 0
        self.actions = {"punch": {"damage": 1, "range": 1}}
        self.inventory = {"gold": 0, "meat": 0}


class World:
    def __init__(self):
        self.grid = [[None for _ in range(ROWS)] for _ in range(COLS)]
        self.walls = set()
        self.generate_dungeon()
        self.spawn_entities()

    def generate_dungeon(self):
        # Simple maze generation
        for x in range(COLS):
            for y in range(ROWS):
                if random.random() < 0.3 and (x, y) not in [(COLS // 2, ROWS // 2)]:
                    self.walls.add((x, y))

    def spawn_entities(self):
        self.trapper = Entity(
            5,
            5,
            "T",
            (150, 75, 0),
            "Old Trapper",
            "Trades meat for gold",
            behavior="trader",
        )
        self.bunny_hut = Entity(
            COLS - 5,
            ROWS - 5,
            "H",
            (200, 150, 100),
            "Bunny Hut",
            "Spawns delicious friends",
        )


class RogueLike:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(SCREEN_SIZE)
        self.font = pygame.font.SysFont("Courier", 14)
        self.clock = pygame.time.Clock()
        self.world = World()
        self.player = Player()
        self.enemies = self.create_enemies()
        self.turn_count = 0
        self.show_help = False
        self.message_log = deque(maxlen=10)

    def create_enemies(self):
        return [
            Entity(
                10,
                10,
                "S",
                (120, 80, 200),
                "Shardling Slime",
                "Seeps through cracks",
                behavior="random",
            ),
            Entity(
                15,
                15,
                "B",
                (200, 60, 60),
                "Bloodsteel Bandit",
                "Hunts the living",
                behavior="chase",
            ),
            Entity(
                20,
                20,
                "G",
                (160, 30, 160),
                "Gloom Specter",
                "Phases through walls",
                behavior="phase",
            ),
        ]

    # --- Core Gameplay Functions ---
    def move_entity(self, entity, dx, dy):
        new_x = entity.x + dx
        new_y = entity.y + dy
        if 0 <= new_x < COLS and 0 <= new_y < ROWS:
            if (new_x, new_y) not in self.world.walls:
                entity.x = new_x
                entity.y = new_y
                return True
        return False

    def enemy_ai(self):
        for enemy in self.enemies:
            if enemy.behavior == "random":
                dx, dy = random.choice([(0, 1), (0, -1), (1, 0), (-1, 0)])
                self.move_entity(enemy, dx, dy)
            elif enemy.behavior == "chase":
                # Simple chase logic
                dx = 1 if self.player.x > enemy.x else -1
                dy = 1 if self.player.y > enemy.y else -1
                self.move_entity(enemy, dx, dy)
            elif enemy.behavior == "phase":
                # Phase through walls
                enemy.x = (enemy.x + random.choice([-1, 1])) % COLS
                enemy.y = (enemy.y + random.choice([-1, 1])) % ROWS

    def handle_combat(self):
        # Check for adjacent enemies when punching
        pass

    def update_economy(self):
        # Bunny spawning and meat drops
        if random.random() < 0.05:  # 5% chance per turn
            self.spawn_bunny()

    def spawn_bunny(self):
        pass

    # --- UI Rendering ---
    def draw_grid(self):
        for x in range(0, COLS * CELL_SIZE, CELL_SIZE):
            pygame.draw.line(self.screen, COLORS["grid"], (x, 0), (x, ROWS * CELL_SIZE))
        for y in range(0, ROWS * CELL_SIZE, CELL_SIZE):
            pygame.draw.line(self.screen, COLORS["grid"], (0, y), (COLS * CELL_SIZE, y))

    def draw_ui(self):
        panel_x = COLS * CELL_SIZE + 10
        # Stats panel
        stats = [
            f"Gold: {self.player.gold}",
            f"Meat: {self.player.meat}",
            f"Health: {self.player.health}",
            f"Turn: {self.turn_count}",
            "---Actions---",
            "[P] Punch (1 dmg)",
            "[H] Help",
        ]
        for i, text in enumerate(stats):
            self.screen.blit(
                self.font.render(text, True, COLORS["text"]), (panel_x, 10 + i * 20)
            )

    def run(self):
        running = True
        while running:
            self.screen.fill(COLORS["background"])

            # Draw world
            for wall in self.world.walls:
                pygame.draw.rect(
                    self.screen,
                    COLORS["wall"],
                    (wall[0] * CELL_SIZE, wall[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                )

            # Draw entities
            for enemy in self.enemies:
                pygame.draw.circle(
                    self.screen,
                    enemy.color,
                    (
                        enemy.x * CELL_SIZE + CELL_SIZE // 2,
                        enemy.y * CELL_SIZE + CELL_SIZE // 2,
                    ),
                    CELL_SIZE // 2,
                )

            # Draw player
            pygame.draw.circle(
                self.screen,
                COLORS["player"],
                (
                    self.player.x * CELL_SIZE + CELL_SIZE // 2,
                    self.player.y * CELL_SIZE + CELL_SIZE // 2,
                ),
                CELL_SIZE // 2,
            )

            self.draw_grid()
            self.draw_ui()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_h:
                        self.show_help = not self.show_help
                    elif event.key == pygame.K_p:  # Punch
                        pass
                    elif event.key in (
                        pygame.K_UP,
                        pygame.K_DOWN,
                        pygame.K_LEFT,
                        pygame.K_RIGHT,
                    ):
                        dir_map = {
                            pygame.K_UP: Direction.UP,
                            pygame.K_DOWN: Direction.DOWN,
                            pygame.K_LEFT: Direction.LEFT,
                            pygame.K_RIGHT: Direction.RIGHT,
                        }
                        dx, dy = dir_map[event.key].value
                        if self.move_entity(self.player, dx, dy):
                            self.turn_count += 1
                            self.enemy_ai()
                            self.update_economy()

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()


if __name__ == "__main__":
    game = RogueLike()
    game.run()
