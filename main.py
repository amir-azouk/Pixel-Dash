import math
import time
from typing import List
import pygame
import sys

# Set window dimensions
WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768

# Define road parameters
roadW = 2250  # road width (left to right)
segL = 200  # segment length (top to bottom)
camD = 0.84  # camera depth
show_N_seg = 300  # number of segments to display

# Define colors using pygame.Color objects
dark_grass = pygame.Color(0, 154, 0)
light_grass = pygame.Color(16, 200, 16)
white_rumble = pygame.Color(255, 255, 255)
black_rumble = pygame.Color(0, 0, 0)
dark_road = pygame.Color(105, 105, 105)
light_road = pygame.Color(107, 107, 107)

# Define a class to represent a line in the game
class Line:
    def __init__(self, i):
        self.i = i
        self.x = self.y = self.z = 0.0  # game position (3D space)
        self.X = self.Y = self.W = 0.0  # game position (2D projection)
        self.scale = 0.0  # scale from camera position
        self.curve = 0.0  # curve radius
        self.spriteX = 0.0  # sprite position X
        self.clip = 0.0  # correct sprite Y position
        self.sprite: pygame.Surface = None
        self.sprite_rect: pygame.Rect = None

        # Colors for different elements
        self.grass_color: pygame.Color = "black"
        self.rumble_color: pygame.Color = "black"
        self.road_color: pygame.Color = "black"

    # Project the 3D game position onto 2D screen space
    def project(self, camX: int, camY: int, camZ: int):
        self.scale = camD / (self.z - camZ)
        self.X = (1 + self.scale * (self.x - camX)) * WINDOW_WIDTH / 2
        self.Y = (1 - self.scale * (self.y - camY)) * WINDOW_HEIGHT / 2
        self.W = self.scale * roadW * WINDOW_WIDTH / 2

    # Draw a sprite on the screen
    def drawSprite(self, draw_surface: pygame.Surface):
        if self.sprite is None:
            return
        w = self.sprite.get_width()
        h = self.sprite.get_height()
        destX = self.X + self.scale * self.spriteX * WINDOW_WIDTH / 2
        destY = self.Y + 4
        destW = w * self.W / 266
        destH = h * self.W / 266

        destX += destW * self.spriteX
        destY += destH * -1

        clipH = destY + destH - self.clip
        if clipH < 0:
            clipH = 0
        if clipH >= destH:
            return

        if destW > w:
            return

        scaled_sprite = pygame.transform.scale(self.sprite, (int(destW), int(destH)))
        crop_surface = scaled_sprite.subsurface(0, 0, destW, destH - clipH)

        draw_surface.blit(crop_surface, (destX, destY))

# Function to draw a quadrilateral on the screen
def drawQuad(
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

# Class to represent the game window
class GameWindow:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Pixel Dash")
        self.window_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.last_time = time.time()
        self.dt = 0

        # Load and scale background image
        self.background_image = pygame.image.load("images/day_background.jpg")
        if pygame.image.get_extended():
            self.background_image = pygame.transform.scale(
            self.background_image, (int(WINDOW_WIDTH *1. ), int(WINDOW_HEIGHT * 1
            ))
        )
        self.background_rect = self.background_image.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        self.scroll_speed = 5  # Adjust this value to control the scrolling speed

        # Load sprites
        self.sprites: List[pygame.Surface] = []
        for i in range(1, 8):
            self.sprites.append(pygame.image.load(f"images/{i}.png").convert_alpha())

    # Main game loop
    def run(self):
        # Create road lines for each segment
        lines: List[Line] = []
        for i in range(1600):
            line = Line(i)
            line.z = (
                i * segL + 0.00001
            )  # Adding a small value avoids Line.project() errors

            # Set colors for grass, rumble, and road
            grass_color = light_grass if (i // 3) % 2 else dark_grass
            rumble_color = white_rumble if (i // 3) % 2 else black_rumble
            road_color = light_road if (i // 3) % 2 else dark_road

            line.grass_color = grass_color
            line.rumble_color = rumble_color
            line.road_color = road_color

            # Add curves and sprites to the road segments
            if 300 < i < 700:
                line.curve = 0.5
            if i > 750:
                line.y = math.sin(i / 30.0) * 1500
            if i > 1100:
                line.curve = -0.7
            if i < 300 and i % 20 == 0:
                line.spriteX = -2.5
                line.sprite = self.sprites[4]
            if i % 17 == 0:
                line.spriteX = 2.0
                line.sprite = self.sprites[5]
            if i > 300 and i % 20 == 0:
                line.spriteX = -0.7
                line.sprite = self.sprites[3]
            if i > 800 and i % 20 == 0:
                line.spriteX = -1.2
                line.sprite = self.sprites[0]
            if i == 400:
                line.spriteX = -1.2
                line.sprite = self.sprites[6]

            lines.append(line)

        N = len(lines)
        pos = 0
        playerX = 0  # Player starts at the center of the road
        playerY = 1500  # Camera height offset

        while True:
            self.dt = time.time() - self.last_time
            self.last_time = time.time()
            self.window_surface.fill((105, 205, 4))

            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            speed = 0
            keys = pygame.key.get_pressed()
            if keys[pygame.K_UP]:
                speed += segL
            if keys[pygame.K_DOWN]:
                speed -= segL
            if keys[pygame.K_RIGHT]:
                playerX += 200
            if keys[pygame.K_LEFT]:
                playerX -= 200
            if keys[pygame.K_w]:
                playerY += 100
            if keys[pygame.K_s]:
                playerY -= 100
            if playerY < 500:
                playerY = 500
            if keys[pygame.K_TAB]:
                speed *= 2
            pos += speed

            while pos >= N * segL:
                pos -= N * segL
            while pos < 0:
                pos += N * segL
            startPos = pos // segL

            x = dx = 0.0
            camH = lines[startPos].y + playerY
            maxy = WINDOW_HEIGHT

            self.window_surface.blit(self.background_image, self.background_rect)

            for n in range(startPos, startPos + show_N_seg):
                current = lines[n % N]
                current.project(playerX - x, camH, pos - (N * segL if n >= N else 0))
                x += dx
                dx += current.curve
                current.clip = maxy

                if current.Y >= maxy:
                    continue
                maxy = current.Y

                prev = lines[(n - 1) % N]

                drawQuad(
                    self.window_surface,
                    current.grass_color,
                    0,
                    prev.Y,
                    WINDOW_WIDTH,
                    0,
                    current.Y,
                    WINDOW_WIDTH,
                )
                drawQuad(
                    self.window_surface,
                    current.rumble_color,
                    prev.X,
                    prev.Y,
                    prev.W * 1.2,
                    current.X,
                    current.Y,
                    current.W * 1.2,
                )
                drawQuad(
                    self.window_surface,
                    current.road_color,
                    prev.X,
                    prev.Y,
                    prev.W,
                    current.X,
                    current.Y,
                    current.W,
                )

            for n in range(startPos + show_N_seg, startPos + 1, -1):
                lines[n % N].drawSprite(self.window_surface)

            pygame.display.update()
            self.clock.tick(60)

# Entry point of the program
if __name__ == "__main__":
    game = GameWindow()
    game.run()