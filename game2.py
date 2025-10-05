import math
import time
from typing import List
import pygame
import sys

# Constants for the game window
WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
ROAD_WIDTH = 2000
SEGMENT_LENGTH = 200
CAMERA_DEPTH = 0.84
SHOW_N_SEGMENTS = 300
DARK_GRASS_COLOR = pygame.Color(0, 154, 0)
LIGHT_GRASS_COLOR = pygame.Color(16, 200, 16)
WHITE_RUMBLE_COLOR = pygame.Color(255, 255, 255)
BLACK_RUMBLE_COLOR = pygame.Color(0, 0, 0)
DARK_ROAD_COLOR = pygame.Color(105, 105, 105)
LIGHT_ROAD_COLOR = pygame.Color(107, 107, 107)

class Line:
    def __init__(self, index):
        # Initialize properties for each line
        self.index = index
        self.x = self.y = self.z = 0.0  # game position (3D space)
        self.X = self.Y = self.W = 0.0  # game position (2D projection)
        self.scale = 0.0  # scale from camera position
        self.curve = 0.0  # curve radius
        self.spriteX = 0.0  # sprite position X
        self.clip = 0.0  # correct sprite Y position
        self.sprite: pygame.Surface = None
        self.sprite_rect: pygame.Rect = None
        self.grass_color: pygame.Color = DARK_GRASS_COLOR
        self.rumble_color: pygame.Color = BLACK_RUMBLE_COLOR
        self.road_color: pygame.Color = DARK_ROAD_COLOR

    def project(self, camX: int, camY: int, camZ: int):
        # Project the 3D position to 2D based on the camera position
        self.scale = CAMERA_DEPTH / (self.z - camZ)
        self.X = (1 + self.scale * (self.x - camX)) * WINDOW_WIDTH / 2
        self.Y = (1 - self.scale * (self.y - camY)) * WINDOW_HEIGHT / 2
        self.W = self.scale * ROAD_WIDTH * WINDOW_WIDTH / 2

    def draw_sprite(self, draw_surface: pygame.Surface):
        # Draw the sprite on the surface based on the projected position
        if self.sprite is None:
            return
        # ... (sprite drawing logic)

def draw_quad(
    surface: pygame.Surface,
    color: pygame.Color,
    x1: int,
    y1: int,
    w1: int,
    x2: int,
    y2: int,
    w2: int,
):
    pygame.draw.polygon(
        surface, color, [(x1 - w1, y1), (x2 - w2, y2), (x2 + w2, y2), (x1 + w1, y1)]
    )

class GameWindow:
    def __init__(self):
        # Initialize the game window
        pygame.init()
        pygame.display.set_caption("Racing Pseudo 3D")
        self.window_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.last_time = time.time()
        self.dt = 0
        #  (initialize background and sprites)

    def handle_events(self):
        # Handle user input events
        for event in pygame.event.get([pygame.QUIT]):
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

    def update_background_position(self, speed, start_line):
        if speed != 0:
            self.background_rect.x -= lines[start_line].curve * 2 * (speed / abs(speed))
        if self.background_rect.right < WINDOW_WIDTH or self.background_rect.left > 0:
            self.background_rect.x = -WINDOW_WIDTH

    def draw_road_segments(self, lines, start_line):
        max_y = WINDOW_HEIGHT
        for n in range(start_line, start_line + SHOW_N_SEGMENTS):
            current = lines[n % len(lines)]
            current.project(player_x - x, camera_height, position - (len(lines) * SEGMENT_LENGTH if n >= len(lines) else 0))
            x += dx
            dx += current.curve
            current.clip = max_y
            if current.Y >= max_y:
                continue
            max_y = current.Y
            prev = lines[(n - 1) % len(lines)]
            draw_quad(
                self.window_surface,
                current.grass_color,
                0,
                prev.Y,
                WINDOW_WIDTH,
                0,
                current.Y,
                WINDOW_WIDTH,
            )
            draw_quad(
                self.window_surface,
                current.rumble_color,
                prev.X,
                prev.Y,
                prev.W * 1.2,
                current.X,
                current.Y,
                current.W * 1.2,
            )
            draw_quad(
                self.window_surface,
                current.road_color,
                prev.X,
                prev.Y,
                prev.W,
                current.X,
                current.Y,
                current.W,
            )

    def draw_sprites(self, lines, start_line):
        for n in range(start_line + SHOW_N_SEGMENTS, start_line, -1):
            lines[n % len(lines)].draw_sprite(self.window_surface)

    def run(self):
        # ... (initialize lines, sprites, and other game elements)
        player_x = 0
        player_y = 1500
        position = 0
        while True:
            self.dt = time.time() - self.last_time
            self.last_time = time.time()
            self.window_surface.fill((105, 205, 4))
            self.handle_events()
            speed = 0
            keys = pygame.key.get_pressed()
            # ... (handle user input)
            position += speed
            while position >= len(lines) * SEGMENT_LENGTH:
                position -= len(lines) * SEGMENT_LENGTH
            while position < 0:
                position += len(lines) * SEGMENT_LENGTH
            start_line = int(position / SEGMENT_LENGTH)
            x = dx = 0.0
            camera_height = lines[start_line].y + player_y
            self.update_background_position(speed, start_line)
            self.window_surface.blit(self.background_surface, self.background_rect)
            self.draw_road_segments(lines, start_line)
            self.draw_sprites(lines, start_line)
            pygame.display.update()
            self.clock.tick(60)

# Entry point for the program
if __name__ == "__main__":
    game = GameWindow()
    game.run()