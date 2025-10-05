import pygame
import sys
import os
import json
from pygame import mixer

pygame.init()
mixer.init()

# List of menu music tracks
menu_music_tracks = ["menumusic.mp3", "menumusic2.mp3", "menumusic3.mp3", "menumusic4.mp3", "menumusic5.mp3"]

# Load the last played music index from a file
last_played_index_file = "last_played_index.json"

# Try to load the last played index from the file
try:
    with open(last_played_index_file, "r") as file:
        last_played_index = json.load(file)
except (json.JSONDecodeError, FileNotFoundError):
    last_played_index = 0

# Play music on the menu screen
mixer.music.load(menu_music_tracks[last_played_index])
mixer.music.play(-1)

# Save the currently playing track index to the file
next_index = (last_played_index + 1) % len(menu_music_tracks)
with open(last_played_index_file, "w") as file:
    json.dump(next_index, file)

# Load Button Click Sound Effect
button_click_sound = mixer.Sound("buttonclick.mp3")

# Set the dimensions of the screen
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))

pygame.display.set_caption("Pixel Dash")

# Load background image for the main menu
background_image1 = pygame.image.load(os.path.join("Cars", "pixel_menu_bg.jpg"))
background_image = pygame.transform.scale(background_image1, (850, 650))  # Changed to integer values

font_path = os.path.join("Fonts", "PressStart2P-Regular.ttf")
font = pygame.font.Font(font_path, 20)
font_title = pygame.font.Font(font_path, 60)

white = (255, 255, 255)
dark_blue = (16, 62, 147, 255)
light_blue = (77, 198, 255, 255)

play_label = font.render("Play", True, white)
customization_label = font.render("Customization", True, white)
settings_label = font.render("Settings", True, white)
endless_scores_label = font.render("Endless Scores", True, white)

button_radius = 15

def draw_rounded_rect(surface, color, rect, border_radius, border_thickness=0):
    x, y, w, h = rect

    pygame.draw.rect(surface, color, (x + border_radius, y, w - 2 * border_radius, h))
    pygame.draw.rect(surface, color, (x, y + border_radius, w, h - 2 * border_radius))

    pygame.draw.circle(surface, color, (x + border_radius, y + border_radius), border_radius)
    pygame.draw.circle(surface, color, (x + w - border_radius, y + border_radius), border_radius)
    pygame.draw.circle(surface, color, (x + border_radius, y + h - border_radius), border_radius)
    pygame.draw.circle(surface, color, (x + w - border_radius, y + h - border_radius), border_radius)

    if border_thickness > 0:
        pygame.draw.line(surface, color, (x + border_radius, y), (x + w - border_radius, y), width=border_thickness)
        pygame.draw.line(surface, color, (x, y + border_radius), (x, y + h - border_radius), width=border_thickness)
        pygame.draw.line(surface, color, (x + w, y + border_radius), (x + w, y + h - border_radius), width=border_thickness)
        pygame.draw.line(surface, color, (x + border_radius, y + h), (x + w - border_radius, y + h), width=border_thickness)

play_button = pygame.Rect(250, 200, 300, 50, border_radius=button_radius)
customization_button = pygame.Rect(250, 350, 300, 50, border_radius=button_radius)
settings_button = pygame.Rect(250, 275, 300, 50, border_radius=button_radius)
endless_scores_button = pygame.Rect(250, 425, 300, 50, border_radius=button_radius)

back_button = pygame.Rect(50, 50, 100, 50)
back_label = font.render("BACK", True, white)

def play_screen():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if back_button.collidepoint(event.pos):
                    button_click_sound.play()
                    main_menu()

        screen.blit(background_image, (0, 0))
        title_text = font_title.render("Play Menu", True, white)
        title_rect = title_text.get_rect(center=(400, 100))  # Changed to integer values
        screen.blit(title_text, title_rect)

        draw_rounded_rect(screen, dark_blue, play_button, 15, 3)
        draw_rounded_rect(screen, dark_blue, customization_button, 15, 3)
        draw_rounded_rect(screen, dark_blue, settings_button, 15, 3)
        draw_rounded_rect(screen, dark_blue, endless_scores_button, 15, 3)

        screen.blit(customization_label, (customization_button.centerx - customization_label.get_width() // 2, customization_button.centery - customization_label.get_height() // 2))
        screen.blit(settings_label, (settings_button.centerx - settings_label.get_width() // 2, settings_button.centery - settings_label.get_height() // 2))
        screen.blit(play_label, (play_button.centerx - play_label.get_width() // 2, play_button.centery - play_label.get_height() // 2))
        screen.blit(endless_scores_label, (endless_scores_button.centerx - endless_scores_label.get_width() // 2, endless_scores_button.centery - endless_scores_label.get_height() // 2))

        if play_button.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, light_blue, play_button, border_radius=15, width=3)
        elif customization_button.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, light_blue, customization_button, border_radius=15, width=3)
        elif settings_button.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, light_blue, settings_button, border_radius=15, width=3)
        elif endless_scores_button.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, light_blue, endless_scores_button, border_radius=15, width=3)

        pygame.draw.rect(screen, light_blue, back_button, border_radius=15)
        screen.blit(back_label, (65, 63))

        pygame.display.flip()
        pygame.time.Clock().tick(60)

def customization_screen():
    color_square_size = 40
    color_square_gap = 10
    table_rows = 2
    table_columns = 4

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if back_button.collidepoint(event.pos):
                    button_click_sound.play()
                    main_menu()

        screen.blit(background_image, (0, 0))

        # Reduce the font size of the title
        title_text = pygame.font.Font(font_path, 40).render("Customization", True, white)
        title_rect = title_text.get_rect(center=(400, 120))  # Changed to integer values
        screen.blit(title_text, title_rect)

        # Move the Custom Colors heading further down
        custom_colors_heading = font.render("Custom Colors", True, white)
        custom_colors_rect = custom_colors_heading.get_rect(topleft=(50, title_rect.bottom + 20))
        screen.blit(custom_colors_heading, custom_colors_rect)

        # Draw the table of color squares
        for i in range(table_rows):
            for j in range(table_columns):
                color_square_rect = pygame.Rect(50 + j * (color_square_size + color_square_gap),
                                                custom_colors_rect.bottom + 10 + i * (color_square_size + color_square_gap),
                                                color_square_size,
                                                color_square_size)
                pygame.draw.rect(screen, white, color_square_rect, width=1)  # Draw white squares

        # Create a clickable back text
        back_text = font.render("BACK", True, white)
        back_text_rect = back_text.get_rect(topleft=(20, custom_colors_rect.bottom + -155))
        if back_text_rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, light_blue, back_text_rect)
            if pygame.mouse.get_pressed()[0]:  # Check if left mouse button is clicked
                button_click_sound.play()
                main_menu()
        screen.blit(back_text, back_text_rect)

        pygame.display.flip()
        pygame.time.Clock().tick(60)

def settings_screen():
    # Similar structure to play_screen function with Settings-specific content
    pass

def endless_scores_screen():
    # Similar structure to play_screen function with Endless Scores-specific content
    pass

def main_menu():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if play_button.collidepoint(event.pos):
                    button_click_sound.play()
                    play_screen()
                elif customization_button.collidepoint(event.pos):
                    button_click_sound.play()
                    customization_screen()
                elif settings_button.collidepoint(event.pos):
                    button_click_sound.play()
                    settings_screen()
                elif endless_scores_button.collidepoint(event.pos):
                    button_click_sound.play()
                    endless_scores_screen()

        screen.blit(background_image, (0, 0))
        title_text = font_title.render("Pixel Dash", True, white)
        title_rect = title_text.get_rect(center=(400, 100))  # Changed to integer values
        screen.blit(title_text, title_rect)

        draw_rounded_rect(screen, dark_blue, play_button, 15, 3)
        draw_rounded_rect(screen, dark_blue, customization_button, 15, 3)
        draw_rounded_rect(screen, dark_blue, settings_button, 15, 3)
        draw_rounded_rect(screen, dark_blue, endless_scores_button, 15, 3)

        screen.blit(customization_label, (customization_button.centerx - customization_label.get_width() // 2, customization_button.centery - customization_label.get_height() // 2))
        screen.blit(settings_label, (settings_button.centerx - settings_label.get_width() // 2, settings_button.centery - settings_label.get_height() // 2))
        screen.blit(play_label, (play_button.centerx - play_label.get_width() // 2, play_button.centery - play_label.get_height() // 2))
        screen.blit(endless_scores_label, (endless_scores_button.centerx - endless_scores_label.get_width() // 2, endless_scores_button.centery - endless_scores_label.get_height() // 2))

        if play_button.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, light_blue, play_button, border_radius=15, width=3)
        elif customization_button.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, light_blue, customization_button, border_radius=15, width=3)
        elif settings_button.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, light_blue, settings_button, border_radius=15, width=3)
        elif endless_scores_button.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, light_blue, endless_scores_button, border_radius=15, width=3)

        pygame.display.flip()
        pygame.time.Clock().tick(60)

if __name__ == '__main__':
    main_menu()
 