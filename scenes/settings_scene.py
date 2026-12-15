
# scenes/settings_scene.py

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


class SettingsScene(BaseScene):

    def __init__(self, game):
        super().__init__(game)

        self.elapsed_time = 0

        self.fullscreen_button = Button(
            "TOGGLE FULLSCREEN",
            (0, 0, 330, 54),
            self.toggle_fullscreen
        )

        self.back_button = Button(
            "BACK TO MENU",
            (0, 0, 240, 48),
            self.back
        )

        self.layout()

    def layout(self):

        width, height = self.screen.get_size()

        panel_width = min(850, int(width * 0.76))
        panel_height = min(500, int(height * 0.78))

        panel_width = min(panel_width, width - 40)
        panel_height = min(panel_height, height - 40)

        self.panel = pygame.Rect(
            (width - panel_width) // 2,
            (height - panel_height) // 2,
            panel_width,
            panel_height
        )

        center_x = self.panel.centerx

        self.fullscreen_button.rect = pygame.Rect(
            center_x - 165,
            self.panel.y + 250,
            330,
            54
        )

        self.back_button.rect = pygame.Rect(
            center_x - 120,
            self.panel.bottom - 65,
            240,
            48
        )

        self.screen_size = (width, height)

    def toggle_fullscreen(self):
        self.game.toggle_fullscreen()
        self.screen = self.game.screen
        self.layout()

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

        if self.screen.get_size() != self.screen_size:
            self.layout()

        self.fullscreen_button.update(dt)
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
            "SYSTEM CONFIGURATION",
            (self.panel.x + 40, self.panel.y + 38)
        )

        draw_text(
            screen,
            "SETTINGS",
            40,
            CYAN,
            (self.panel.centerx, self.panel.y + 95),
            bold=True
        )

        # Display settings card
        card = pygame.Rect(
            self.panel.x + 45,
            self.panel.y + 145,
            self.panel.width - 90,
            85
        )

        draw_panel(
            screen,
            card,
            color=(20, 37, 57),
            border_color=(43, 76, 105)
        )

        draw_text(
            screen,
            "DISPLAY MODE",
            17,
            WHITE,
            (card.x + 25, card.centery - 13),
            center=False,
            bold=True
        )

        draw_text(
            screen,
            "Change between windowed and fullscreen mode",
            13,
            MUTED,
            (card.x + 25, card.centery + 13),
            center=False
        )

        status = (
            "FULLSCREEN ON"
            if self.game.fullscreen
            else "WINDOWED MODE"
        )

        status_color = CYAN if self.game.fullscreen else MUTED

        status_rect = pygame.Rect(
            card.right - 180,
            card.centery - 17,
            150,
            34
        )

        draw_panel(
            screen,
            status_rect,
            color=(18, 48, 66),
            border_color=(38, 105, 135)
        )

        draw_text(
            screen,
            status,
            11,
            status_color,
            status_rect.center,
            bold=True
        )

        self.fullscreen_button.draw(screen)
        self.back_button.draw(screen)
