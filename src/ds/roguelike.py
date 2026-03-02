import pygame
import random
from enum import Enum

# Game Constants
GRID_SIZE = 200
CELL_SIZE = 20
COLS = ROWS = GRID_SIZE // CELL_SIZE
PANEL_WIDTH = 300
# SCREEN_SIZE = (GRID_SIZE + PANEL_WIDTH, GRID_SIZE)
# bigger screensize
SCREEN_SIZE = (GRID_SIZE * 2 + PANEL_WIDTH * 2, GRID_SIZE * 2)

# Colors
COLORS = {
    "background": (30, 30, 40),
    "grid": (50, 50, 60),
    "player": (200, 220, 255),
    "text": (220, 220, 220),
    "enemy": (180, 60, 60),
    "item": (90, 180, 110),
}


class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


class Entity:
    def __init__(self, x, y, char, color, name, description):
        self.x = x
        self.y = y
        self.char = char
        self.color = color
        self.name = name
        self.description = description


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
        self.armor = 0
        self.inventory = []
        self.action_items = []


class Item:
    def __init__(self, key, name, effect, flavor):
        self.key = key
        self.name = name
        self.effect = effect
        self.flavor = flavor


# Unique Items
TEMPORAL_ITEMS = [
    Item(
        "a",
        "Temporal Pocketwatch",
        "Rewind 3 turns",
        "A cracked watch filled with swirling mist",
    ),
    Item(
        "s",
        "Soul Lantern",
        "Reveal hidden paths/entities",
        "Glows with trapped whispers",
    ),
    Item(
        "d",
        "Berserker's Totem",
        "Double damage (lose 10% HP)",
        "Carved from a dead god's bone",
    ),
    Item(
        "f",
        "Phase Locket",
        "Become intangible for 1 turn",
        "Contains a fragment of the Void",
    ),
    Item(
        "g",
        "Oblivion Charge",
        "Destroy all walls in radius",
        "Humms with unstable energy",
    ),
]

# Enemy Types
ENEMIES = [
    Entity(
        5,
        5,
        "S",
        (120, 80, 200),
        "Shardling Slime",
        "A gelatinous mass holding temporal fragments\nDrops: Chrono Gel (Heal 20 HP)",
    ),
    Entity(
        8,
        8,
        "B",
        (200, 60, 60),
        "Bloodsteel Bandit",
        "Mercenary fused with living metal\nDrops: Vile Dagger (+5 armor pierce)",
    ),
    Entity(
        12,
        12,
        "W",
        (40, 150, 80),
        "Wight of the Cycle",
        "Undead temporal warden\nDrops: Soulkey (Reveal secret rooms)",
    ),
    Entity(
        15,
        15,
        "G",
        (160, 30, 160),
        "Gloom Specter",
        "Parasitic void entity\nDrops: Eclipse Shard (Blind enemies)",
    ),
]


class RogueLike:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(SCREEN_SIZE)
        self.font = pygame.font.SysFont("Courier", 18)
        self.clock = pygame.time.Clock()
        self.player = Player()
        self.enemies = ENEMIES.copy()
        self.turn_count = 0
        self.show_help = False

    def draw_grid(self):
        for x in range(0, GRID_SIZE, CELL_SIZE):
            pygame.draw.line(self.screen, COLORS["grid"], (x, 0), (x, GRID_SIZE))
        for y in range(0, GRID_SIZE, CELL_SIZE):
            pygame.draw.line(self.screen, COLORS["grid"], (0, y), (GRID_SIZE, y))

    def draw_ui(self):
        # Help screen
        if self.show_help:
            help_text = [
                "h: Toggle help",
                "Arrow keys: Move",
                "a-f: Use items",
                "Space: Wait turn",
                "q: Quit",
            ]
            for i, text in enumerate(help_text):
                surface = self.font.render(text, True, COLORS["text"])
                self.screen.blit(surface, (10, 10 + i * 20))

        # Inventory panel
        panel_x = GRID_SIZE + 10
        pygame.draw.rect(
            self.screen, COLORS["background"], (GRID_SIZE, 0, PANEL_WIDTH, GRID_SIZE)
        )

        # Action items
        for i, item in enumerate(TEMPORAL_ITEMS):
            text = f"[{item.key}] {item.name}: {item.flavor}"
            surface = self.font.render(text, True, COLORS["item"])
            self.screen.blit(surface, (panel_x, 10 + i * 40))

        # Status
        status = [
            f"Health: {self.player.health}",
            f"Armor: {self.player.armor}",
            f"Turn: {self.turn_count}",
            "Enemies:",
        ]
        for i, text in enumerate(status):
            surface = self.font.render(text, True, COLORS["text"])
            self.screen.blit(surface, (panel_x, 200 + i * 20))

        # Enemy list
        for i, enemy in enumerate(self.enemies):
            text = f"{enemy.char} {enemy.name}"
            surface = self.font.render(text, True, enemy.color)
            self.screen.blit(surface, (panel_x, 280 + i * 20))

    def handle_items(self, key):
        for item in TEMPORAL_ITEMS:
            if key == item.key:
                print(f"Used {item.name}: {item.effect}")
                # Add item effect implementation
                return True
        return False

    def run(self):
        running = True
        while running:
            self.screen.fill(COLORS["background"])
            self.draw_grid()
            self.draw_ui()

            # Draw entities
            for enemy in self.enemies:
                pygame.draw.rect(
                    self.screen,
                    enemy.color,
                    (enemy.x * CELL_SIZE, enemy.y * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                )

            pygame.draw.rect(
                self.screen,
                self.player.color,
                (
                    self.player.x * CELL_SIZE,
                    self.player.y * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE,
                ),
            )

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_h:
                        self.show_help = not self.show_help
                    elif event.key in [
                        pygame.K_a,
                        pygame.K_s,
                        pygame.K_d,
                        pygame.K_f,
                        pygame.K_g,
                    ]:
                        self.handle_items(chr(event.key))
                    elif event.key == pygame.K_q:
                        running = False
                    else:  # Movement
                        dir_map = {
                            pygame.K_UP: Direction.UP,
                            pygame.K_DOWN: Direction.DOWN,
                            pygame.K_LEFT: Direction.LEFT,
                            pygame.K_RIGHT: Direction.RIGHT,
                        }
                        if event.key in dir_map:
                            dx, dy = dir_map[event.key].value
                            self.player.x = max(0, min(COLS - 1, self.player.x + dx))
                            self.player.y = max(0, min(ROWS - 1, self.player.y + dy))
                            self.turn_count += 1

            pygame.display.flip()
            self.clock.tick(10)

        pygame.quit()


if __name__ == "__main__":
    game = RogueLike()
    game.run()
