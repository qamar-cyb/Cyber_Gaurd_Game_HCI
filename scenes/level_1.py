
# scenes/level_1.py

import pygame

from core.base_scene import BaseScene

from ui.buttons import Button

from ui.theme import (
    draw_background,
    draw_text,
    draw_panel
)

from settings import COLORS


class Level1Scene(BaseScene):

    def __init__(self, game):

        super().__init__(game)

        self.elapsed_time = 0

        self.back_button = Button(
            "BACK TO MENU",
            (0, 0, 250, 55),
            self.back_to_menu
        )

    def back_to_menu(self):

        from scenes.main_menu import MainMenuScene

        self.game.change_scene(MainMenuScene)

    def handle_event(self, event):

        self.back_button.handle_event(event)

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                self.back_to_menu()

    def update(self, dt):

        self.elapsed_time += dt

    def draw(self, screen):

        width, height = screen.get_size()

        draw_background(screen, self.elapsed_time)

        panel = pygame.Rect(
            width * 0.15,
            height * 0.18,
            width * 0.70,
            height * 0.64
        )

        draw_panel(screen, panel)

        draw_text(
            screen,
            "LEVEL 01",
            25,
            COLORS["muted"],
            (width / 2, height * 0.30)
        )

        draw_text(
            screen,
            "ENCRYPTED DISTRICT",
            42,
            COLORS["cyan"],
            (width / 2, height * 0.40),
            bold=True
        )

        draw_text(
            screen,
            "The actual level environment is coming next.",
            19,
            COLORS["white"],
            (width / 2, height * 0.52)
        )

        draw_text(
            screen,
            "CAESAR CIPHER | ENCRYPTION & DECRYPTION",
            16,
            COLORS["muted"],
            (width / 2, height * 0.60)
        )

        self.back_button.rect = pygame.Rect(
            width / 2 - 125,
            height * 0.68,
            250,
            55
        )

        self.back_button.draw(screen)
