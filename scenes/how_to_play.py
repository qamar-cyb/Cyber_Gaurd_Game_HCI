
# scenes/how_to_play.py

import pygame

from core.base_scene import BaseScene

from ui.buttons import Button

from ui.theme import (
    draw_background,
    draw_text,
    draw_panel
)

from settings import COLORS


class HowToPlayScene(BaseScene):

    def __init__(self, game):

        super().__init__(game)

        self.elapsed_time = 0

        self.back_button = Button(
            "BACK TO MENU",
            (0, 0, 250, 55),
            self.back
        )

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

    def draw(self, screen):

        width, height = screen.get_size()

        draw_background(screen, self.elapsed_time)

        panel = pygame.Rect(
            width * 0.12,
            height * 0.10,
            width * 0.76,
            height * 0.80
        )

        draw_panel(screen, panel)

        draw_text(
            screen,
            "HOW TO PLAY",
            40,
            COLORS["cyan"],
            (width / 2, height * 0.20),
            bold=True
        )

        controls = [
            ("A / LEFT ARROW", "Move Left"),
            ("D / RIGHT ARROW", "Move Right"),
            ("SPACE", "Jump"),
            ("E", "Interact with Objects"),
            ("F", "Examine Objects"),
            ("H", "Request a Hint"),
            ("I", "Open Inventory"),
            ("ESC", "Pause Game"),
        ]

        start_y = height * 0.32

        for index, (key, action) in enumerate(controls):

            y = start_y + index * 39

            draw_text(
                screen,
                key,
                18,
                COLORS["cyan"],
                (width * 0.34, y),
                bold=True
            )

            draw_text(
                screen,
                action,
                18,
                COLORS["white"],
                (width * 0.62, y),
                bold=True
            )

        self.back_button.rect = pygame.Rect(
            width / 2 - 125,
            height * 0.82,
            250,
            55
        )

        self.back_button.draw(screen)
