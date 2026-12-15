
# scenes/settings_scene.py

import pygame

from core.base_scene import BaseScene

from ui.buttons import Button

from ui.theme import (
    draw_background,
    draw_text,
    draw_panel
)

from settings import COLORS


class SettingsScene(BaseScene):

    def __init__(self, game):

        super().__init__(game)

        self.elapsed_time = 0

        self.fullscreen_button = Button(
            "TOGGLE FULLSCREEN",
            (0, 0, 350, 60),
            self.toggle_fullscreen
        )

        self.back_button = Button(
            "BACK",
            (0, 0, 250, 55),
            self.back
        )

    def toggle_fullscreen(self):

        self.game.toggle_fullscreen()

        self.screen = self.game.screen

    def back(self):

        from scenes.main_menu import MainMenuScene

        self.game.change_scene(MainMenuScene)

    def handle_event(self, event):

        self.fullscreen_button.handle_event(event)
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
            width * 0.20,
            height * 0.16,
            width * 0.60,
            height * 0.68
        )

        draw_panel(screen, panel)

        draw_text(
            screen,
            "SETTINGS",
            42,
            COLORS["cyan"],
            (width / 2, height * 0.28),
            bold=True
        )

        status = (
            "ENABLED"
            if self.game.fullscreen
            else "DISABLED"
        )

        draw_text(
            screen,
            f"Fullscreen: {status}",
            21,
            COLORS["white"],
            (width / 2, height * 0.43)
        )

        self.fullscreen_button.rect = pygame.Rect(
            width / 2 - 175,
            height * 0.52,
            350,
            60
        )

        self.back_button.rect = pygame.Rect(
            width / 2 - 125,
            height * 0.70,
            250,
            55
        )

        self.fullscreen_button.draw(screen)
        self.back_button.draw(screen)
