
# scenes/tutorial.py

import pygame

from core.base_scene import BaseScene

from ui.buttons import Button

from ui.theme import (
    draw_background,
    draw_text,
    draw_panel
)

from settings import COLORS


class TutorialScene(BaseScene):

    def __init__(self, game):

        super().__init__(game)

        self.elapsed_time = 0

        self.start_button = Button(
            "ENTER ENCRYPTED DISTRICT",
            (0, 0, 400, 60),
            self.start_level
        )

        self.back_button = Button(
            "BACK TO MENU",
            (0, 0, 250, 50),
            self.back_to_menu
        )

    def start_level(self):

        from scenes.level_1 import Level1Scene

        self.game.change_scene(Level1Scene)

    def back_to_menu(self):

        from scenes.main_menu import MainMenuScene

        self.game.change_scene(MainMenuScene)

    def handle_event(self, event):

        self.start_button.handle_event(event)
        self.back_button.handle_event(event)

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                self.back_to_menu()

    def update(self, dt):

        self.elapsed_time += dt

        mouse_position = pygame.mouse.get_pos()

        self.start_button.hovered = (
            self.start_button.rect.collidepoint(mouse_position)
        )

        self.back_button.hovered = (
            self.back_button.rect.collidepoint(mouse_position)
        )

    def draw(self, screen):

        width, height = screen.get_size()

        draw_background(
            screen,
            self.elapsed_time
        )

        panel = pygame.Rect(
            width * 0.13,
            height * 0.10,
            width * 0.74,
            height * 0.80
        )

        draw_panel(screen, panel)

        draw_text(
            screen,
            "MISSION BRIEFING",
            38,
            COLORS["cyan"],
            (width / 2, height * 0.20),
            bold=True
        )

        draw_text(
            screen,
            "WELCOME TO CYBERNET",
            25,
            COLORS["white"],
            (width / 2, height * 0.30),
            bold=True
        )

        instructions = [
            "A mysterious organization called SHADOW NODE",
            "has compromised the CYBERNET infrastructure.",
            "",
            "You are a cybersecurity agent trapped inside",
            "this digital world. Restore the security systems",
            "and find a way to escape.",
            "",
            "YOUR MISSION: SURVIVE. INVESTIGATE. RESTORE.",
        ]

        start_y = height * 0.40

        for index, line in enumerate(instructions):

            draw_text(
                screen,
                line,
                18,
                COLORS["muted"] if line else COLORS["white"],
                (width / 2, start_y + index * 29)
            )

        self.start_button.rect = pygame.Rect(
            width / 2 - 200,
            height * 0.76,
            400,
            60
        )

        self.back_button.rect = pygame.Rect(
            width / 2 - 125,
            height * 0.86,
            250,
            48
        )

        self.start_button.draw(screen)
        self.back_button.draw(screen)
