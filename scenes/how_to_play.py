
# scenes/how_to_play.py

import pygame

from core.base_scene import BaseScene
from ui.buttons import Button

from ui.theme import (
    draw_background,
    draw_text,
    draw_panel,
    draw_section_label,
    CYAN,
    WHITE,
    MUTED
)


class HowToPlayScene(BaseScene):

    def __init__(self, game):
        super().__init__(game)

        self.elapsed_time = 0

        self.controls = [
            ("A / LEFT ARROW", "MOVE LEFT"),
            ("D / RIGHT ARROW", "MOVE RIGHT"),
            ("SPACE", "JUMP"),
            ("E", "INTERACT WITH OBJECTS"),
            ("F", "EXAMINE OBJECTS"),
            ("H", "REQUEST A HINT"),
            ("I", "OPEN INVENTORY"),
            ("ESC", "PAUSE GAME"),
        ]

        self.back_button = Button(
            "BACK TO MENU",
            (0, 0, 250, 48),
            self.back
        )

        self.layout()

    def layout(self):

        width, height = self.screen.get_size()

        panel_width = min(1000, int(width * 0.82))
        panel_height = min(570, int(height * 0.84))

        panel_width = min(panel_width, width - 40)
        panel_height = min(panel_height, height - 40)

        self.panel = pygame.Rect(
            (width - panel_width) // 2,
            (height - panel_height) // 2,
            panel_width,
            panel_height
        )

        self.back_button.rect = pygame.Rect(
            self.panel.centerx - 125,
            self.panel.bottom - 66,
            250,
            48
        )

        self.screen_size = (width, height)

    def back(self):
        from scenes.main_menu import MainMenuScene
        self.game.change_scene(MainMenuScene)

    def handle_event(self, event):

        self.back_button.handle_event(event)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.back()

    def update(self, dt):

        self.elapsed_time += dt

        if self.screen.get_size() != self.screen_size:
            self.layout()

        self.back_button.update(dt)

    def draw(self, screen):

        self.screen = screen
        self.screen_size = screen.get_size()

        self.layout()

        width, height = screen.get_size()

        draw_background(screen, self.elapsed_time)

        draw_panel(
            screen,
            self.panel,
            color=(14, 25, 43),
            border_color=(39, 75, 105)
        )

        draw_section_label(
            screen,
            "PLAYER GUIDE / CONTROLS",
            (self.panel.x + 42, self.panel.y + 35)
        )

        draw_text(
            screen,
            "HOW TO PLAY",
            38,
            CYAN,
            (self.panel.centerx, self.panel.y + 88),
            bold=True
        )

        draw_text(
            screen,
            "MASTER THE CONTROLS BEFORE ENTERING CYBERNET",
            12,
            MUTED,
            (self.panel.centerx, self.panel.y + 125)
        )

        # Column headings
        header_y = self.panel.y + 170

        draw_text(
            screen,
            "KEYBOARD INPUT",
            12,
            CYAN,
            (self.panel.x + 240, header_y),
            bold=True
        )

        draw_text(
            screen,
            "ACTION",
            12,
            CYAN,
            (self.panel.x + 650, header_y),
            bold=True
        )

        # Control rows
        row_start = self.panel.y + 195
        row_height = 37

        for index, (key, action) in enumerate(self.controls):

            row_y = row_start + index * row_height

            row_rect = pygame.Rect(
                self.panel.x + 55,
                row_y,
                self.panel.width - 110,
                32
            )

            row_color = (
                (20, 39, 58)
                if index % 2 == 0
                else (16, 31, 49)
            )

            pygame.draw.rect(
                screen,
                row_color,
                row_rect,
                border_radius=6
            )

            draw_text(
                screen,
                key,
                13,
                CYAN,
                (self.panel.x + 240, row_rect.centery),
                bold=True
            )

            draw_text(
                screen,
                action,
                13,
                WHITE,
                (self.panel.x + 650, row_rect.centery),
                bold=True
            )

        self.back_button.draw(screen)
