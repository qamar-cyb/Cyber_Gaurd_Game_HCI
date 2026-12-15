
import pygame

from core.base_scene import BaseScene
from ui.buttons import Button

from ui.theme import (
    draw_background,
    draw_text,
    draw_panel,
    draw_section_label,
    RED,
    WHITE,
    GRAPHITE,
    CRIMSON,
)


class TutorialScene(BaseScene):

    def __init__(self, game):
        super().__init__(game)

        self.elapsed_time = 0.0
        self.screen_size = self.screen.get_size()

        # Improved readable story color
        self.story_color = (214, 208, 206)

        self.start_button = Button(
            "ENTER ENCRYPTED DISTRICT",
            (0, 0, 390, 54),
            self.start_level,
        )

        self.back_button = Button(
            "BACK TO MENU",
            (0, 0, 240, 46),
            self.back_to_menu,
        )

        self.layout()

    # --------------------------------------
    # RESPONSIVE LAYOUT
    # --------------------------------------

    def layout(self):

        width, height = self.screen.get_size()

        panel_width = min(
            1000,
            int(width * 0.82),
        )

        panel_height = min(
            560,
            int(height * 0.82),
        )

        panel_width = min(panel_width, width - 40)
        panel_height = min(panel_height, height - 40)

        self.panel = pygame.Rect(
            (width - panel_width) // 2,
            (height - panel_height) // 2 - 30,
            panel_width,
            panel_height,
        )

        center_x = self.panel.centerx

        self.start_button.rect = pygame.Rect(
            center_x - 195,
            self.panel.bottom - 132,
            390,
            54,
        )

        self.back_button.rect = pygame.Rect(
            center_x - 120,
            self.panel.bottom - 65,
            240,
            46,
        )

        # Story and objective positioning
        self.story_start_y = self.panel.y + 210
        self.story_line_spacing = 29

        self.objective_height = 42
        self.objective_gap = 28

        # Objective strip is positioned below the complete story
        story_bottom = (
            self.story_start_y
            + 5 * self.story_line_spacing
        )

        objective_y = story_bottom + self.objective_gap

        self.objective_rect = pygame.Rect(
            self.panel.x + 55,
            objective_y,
            self.panel.width - 110,
            self.objective_height,
        )

        self.screen_size = (width, height)

    # --------------------------------------
    # NAVIGATION
    # --------------------------------------

    def start_level(self):

        from scenes.level_1 import Level1Scene

        self.game.change_scene(Level1Scene)

    def back_to_menu(self):

        from scenes.main_menu import MainMenuScene

        self.game.change_scene(MainMenuScene)

    # --------------------------------------
    # INPUT
    # --------------------------------------

    def handle_event(self, event):

        self.start_button.handle_event(event)
        self.back_button.handle_event(event)

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                self.back_to_menu()

    # --------------------------------------
    # UPDATE
    # --------------------------------------

    def update(self, dt):

        self.elapsed_time += dt

        if self.screen.get_size() != self.screen_size:
            self.layout()

        self.start_button.update(dt)
        self.back_button.update(dt)

    # --------------------------------------
    # DRAW
    # --------------------------------------

    def draw(self, screen):

        self.screen = screen

        if screen.get_size() != self.screen_size:
            self.layout()

        draw_background(
            screen,
            self.elapsed_time,
        )

        # Main briefing panel
        draw_panel(
            screen,
            self.panel,
            color=GRAPHITE,
            border_color=CRIMSON,
        )

        # Top label
        draw_section_label(
            screen,
            "CYBERNET / MISSION CONTROL",
            (
                self.panel.x + 45,
                self.panel.y + 38,
            ),
        )

        # Main heading
        draw_text(
            screen,
            "MISSION BRIEFING",
            38,
            RED,
            (
                self.panel.centerx,
                self.panel.y + 95,
            ),
            bold=True,
        )

        draw_text(
            screen,
            "WELCOME TO CYBERNET",
            23,
            WHITE,
            (
                self.panel.centerx,
                self.panel.y + 145,
            ),
            bold=True,
        )

        # Story briefing
        lines = [
            "A mysterious organization called SHADOW NODE",
            "has compromised the CYBERNET infrastructure.",
            "",
            "You are a cybersecurity agent trapped inside",
            "this digital world. Restore the security systems",
            "and find a way to escape.",
        ]

        for index, line in enumerate(lines):

            if not line:
                continue

            draw_text(
                screen,
                line,
                17,
                self.story_color,
                (
                    self.panel.centerx,
                    self.story_start_y
                    + index * self.story_line_spacing,
                ),
            )

        # Mission objective
        draw_panel(
            screen,
            self.objective_rect,
            color=(22, 4, 4),
            border_color=CRIMSON,
        )

        draw_text(
            screen,
            "YOUR MISSION: SURVIVE. INVESTIGATE. RESTORE.",
            14,
            RED,
            self.objective_rect.center,
            bold=True,
        )

        # Navigation buttons
        self.start_button.draw(screen)
        self.back_button.draw(screen)
