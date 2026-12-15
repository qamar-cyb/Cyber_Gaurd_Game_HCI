
# scenes/main_menu.py

import math
import pygame

from core.base_scene import BaseScene

from ui.buttons import Button

from ui.theme import (
    draw_background,
    draw_text,
    draw_panel,
    draw_section_label,
    CYAN,
    PURPLE,
    WHITE,
    MUTED,
    get_font
)


class MainMenuScene(BaseScene):

    def __init__(self, game):

        super().__init__(game)

        self.elapsed_time = 0

        self.buttons = []

        self.create_buttons()
        self.layout_buttons()

    # ----------------------------------------------
    # BUTTON CREATION
    # ----------------------------------------------

    def create_buttons(self):

        self.buttons = [

            Button(
                "NEW GAME",
                (0, 0, 340, 54),
                self.start_game
            ),

            Button(
                "CONTINUE",
                (0, 0, 340, 54),
                None,
                enabled=False
            ),

            Button(
                "SETTINGS",
                (0, 0, 340, 54),
                self.open_settings
            ),

            Button(
                "HOW TO PLAY",
                (0, 0, 340, 54),
                self.open_how_to_play
            ),

            Button(
                "QUIT GAME",
                (0, 0, 340, 54),
                self.quit_game
            )
        ]

    # ----------------------------------------------
    # RESPONSIVE LAYOUT
    # ----------------------------------------------

    def layout_buttons(self):

        width, height = self.screen.get_size()

        button_width = min(340, int(width * 0.34))
        button_height = 54
        gap = 12

        panel_width = button_width + 60
        panel_height = 480

        panel_x = width * 0.64 - panel_width / 2
        panel_y = height / 2 - panel_height / 2 + 18

        self.menu_panel = pygame.Rect(
            int(panel_x),
            int(panel_y),
            panel_width,
            panel_height
        )

        start_y = panel_y + 105

        for index, button in enumerate(self.buttons):

            button.rect = pygame.Rect(
                int(panel_x + (panel_width - button_width) / 2),
                int(start_y + index * (button_height + gap)),
                button_width,
                button_height
            )

        self.screen_size = (width, height)

    # ----------------------------------------------
    # SCENE NAVIGATION
    # ----------------------------------------------

    def start_game(self):

        from scenes.tutorial import TutorialScene

        self.game.change_scene(TutorialScene)

    def open_settings(self):

        from scenes.settings_scene import SettingsScene

        self.game.change_scene(SettingsScene)

    def open_how_to_play(self):

        from scenes.how_to_play import HowToPlayScene

        self.game.change_scene(HowToPlayScene)

    def quit_game(self):

        self.game.running = False

    # ----------------------------------------------
    # EVENTS
    # ----------------------------------------------

    def handle_event(self, event):

        for button in self.buttons:
            button.handle_event(event)

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                self.quit_game()

    # ----------------------------------------------
    # UPDATE
    # ----------------------------------------------

    def update(self, dt):

        self.elapsed_time += dt

        if self.screen.get_size() != self.screen_size:
            self.layout_buttons()

        mouse_position = pygame.mouse.get_pos()

        for button in self.buttons:

            button.hovered = (
                button.enabled
                and button.rect.collidepoint(mouse_position)
            )

            button.update(dt)

    # ----------------------------------------------
    # BRANDING / LEFT PANEL
    # ----------------------------------------------

    def draw_branding(self, screen, width, height):

        left_x = int(width * 0.09)

        # Small brand label
        draw_section_label(
            screen,
            "CYBERNET SECURITY INITIATIVE",
            (left_x, int(height * 0.20))
        )

        # Decorative logo symbol
        logo_center = (
            left_x + 27,
            int(height * 0.34)
        )

        pulse = 2 * math.sin(self.elapsed_time * 2)

        pygame.draw.circle(
            screen,
            (19, 53, 76),
            logo_center,
            int(31 + pulse)
        )

        pygame.draw.circle(
            screen,
            CYAN,
            logo_center,
            26,
            2
        )

        # Shield-like geometric mark
        shield_points = [
            (logo_center[0], logo_center[1] - 17),
            (logo_center[0] + 15, logo_center[1] - 9),
            (logo_center[0] + 12, logo_center[1] + 11),
            (logo_center[0], logo_center[1] + 19),
            (logo_center[0] - 12, logo_center[1] + 11),
            (logo_center[0] - 15, logo_center[1] - 9)
        ]

        pygame.draw.polygon(
            screen,
            CYAN,
            shield_points,
            2
        )

        pygame.draw.line(
            screen,
            WHITE,
            (logo_center[0] - 7, logo_center[1]),
            (logo_center[0] - 1, logo_center[1] + 6),
            2
        )

        pygame.draw.line(
            screen,
            WHITE,
            (logo_center[0] - 1, logo_center[1] + 6),
            (logo_center[0] + 9, logo_center[1] - 7),
            2
        )

        # Main title
        draw_text(
            screen,
            "CYBERGUARD",
            min(62, int(width * 0.055)),
            WHITE,
            (left_x, int(height * 0.45)),
            center=False,
            bold=True
        )

        # Accent underline
        pygame.draw.rect(
            screen,
            CYAN,
            (left_x, int(height * 0.53), 90, 3),
            border_radius=2
        )

        draw_text(
            screen,
            "ESCAPE THE DIGITAL WORLD",
            17,
            CYAN,
            (left_x, int(height * 0.57)),
            center=False,
            bold=True
        )

        description = [
            "A compromised digital world.",
            "Five security challenges.",
            "One mission: survive and escape."
        ]

        for index, line in enumerate(description):

            draw_text(
                screen,
                line,
                17,
                MUTED,
                (left_x, int(height * 0.66) + index * 27),
                center=False
            )

        # Mission status
        status_y = int(height * 0.85)

        pygame.draw.circle(
            screen,
            (66, 230, 164),
            (left_x + 5, status_y + 7),
            5
        )

        draw_text(
            screen,
            "SYSTEM STATUS: COMPROMISED",
            12,
            (255, 170, 69),
            (left_x + 20, status_y),
            center=False,
            bold=True
        )

    # ----------------------------------------------
    # MENU PANEL
    # ----------------------------------------------

    def draw_menu_panel(self, screen, width, height):

        draw_panel(
            screen,
            self.menu_panel,
            color=(14, 25, 43),
            border_color=(39, 75, 105)
        )

        panel = self.menu_panel

        draw_text(
            screen,
            "MAIN MENU",
            27,
            WHITE,
            (panel.centerx, panel.y + 45),
            bold=True
        )

        draw_text(
            screen,
            "SELECT YOUR NEXT OPERATION",
            11,
            MUTED,
            (panel.centerx, panel.y + 72),
            bold=True
        )

        # Divider
        pygame.draw.line(
            screen,
            (42, 72, 99),
            (panel.x + 28, panel.y + 91),
            (panel.right - 28, panel.y + 91),
            1
        )

        for button in self.buttons:
            button.draw(screen)

        # Bottom status
        draw_text(
            screen,
            "VERSION 1.0.0  |  OFFLINE MODE",
            10,
            MUTED,
            (panel.centerx, panel.bottom - 22)
        )

    # ----------------------------------------------
    # MAIN RENDER
    # ----------------------------------------------

    def draw(self, screen):

        self.screen = screen

        width, height = screen.get_size()

        if (width, height) != self.screen_size:
            self.layout_buttons()

        draw_background(
            screen,
            self.elapsed_time
        )

        self.draw_branding(
            screen,
            width,
            height
        )

        self.draw_menu_panel(
            screen,
            width,
            height
        )

        # Footer
        pygame.draw.line(
            screen,
            (37, 59, 82),
            (int(width * 0.06), height - 42),
            (int(width * 0.94), height - 42),
            1
        )

        draw_text(
            screen,
            "CYBERGUARD PROJECT",
            11,
            MUTED,
            (int(width * 0.06), height - 27),
            center=False
        )

        draw_text(
            screen,
            "YOUR KNOWLEDGE IS YOUR WEAPON",
            11,
            CYAN,
            (int(width * 0.82), height - 27),
            center=True
        )
