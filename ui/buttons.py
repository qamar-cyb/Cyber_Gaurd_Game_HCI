
# ui/buttons.py

import pygame

from settings import COLORS
from ui.theme import get_font


class Button:

    def __init__(
        self,
        text,
        rect,
        callback,
        enabled=True
    ):

        self.text = text
        self.rect = pygame.Rect(rect)

        self.callback = callback
        self.enabled = enabled

        self.hovered = False
        self.animation = 0.0

        self.font = get_font(19, bold=True)

    def handle_event(self, event):

        if not self.enabled:
            return

        if event.type == pygame.MOUSEMOTION:

            self.hovered = self.rect.collidepoint(
                event.pos
            )

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if self.rect.collidepoint(event.pos):

                    if self.callback:
                        self.callback()

    def update(self, dt):

        target = 1.0 if self.hovered and self.enabled else 0.0

        speed = min(1.0, dt * 9)

        self.animation += (
            target - self.animation
        ) * speed

    def draw(self, screen):

        rect = self.rect

        if not self.enabled:
            background = (20, 29, 44)
            text_color = (94, 111, 135)
            border_color = (39, 54, 75)

        else:

            background = (
                int(19 + self.animation * 15),
                int(34 + self.animation * 20),
                int(55 + self.animation * 30)
            )

            text_color = (
                155 + int(self.animation * 79),
                190 + int(self.animation * 46),
                215 + int(self.animation * 40)
            )

            border_color = (
                42 + int(self.animation * 12),
                86 + int(self.animation * 130),
                119 + int(self.animation * 136)
            )

        # Glow
        if self.animation > 0.02:

            glow = pygame.Surface(
                (rect.width + 20, rect.height + 20),
                pygame.SRCALPHA
            )

            pygame.draw.rect(
                glow,
                (40, 180, 245, int(self.animation * 35)),
                glow.get_rect(),
                border_radius=13
            )

            screen.blit(
                glow,
                (rect.x - 10, rect.y - 10)
            )

        # Button body
        pygame.draw.rect(
            screen,
            background,
            rect,
            border_radius=9
        )

        pygame.draw.rect(
            screen,
            border_color,
            rect,
            width=1,
            border_radius=9
        )

        # Left accent
        accent_height = 23 + int(self.animation * 13)

        accent_rect = pygame.Rect(
            rect.x + 2,
            rect.centery - accent_height // 2,
            3,
            accent_height
        )

        pygame.draw.rect(
            screen,
            border_color,
            accent_rect,
            border_radius=3
        )

        # Text
        text_surface = self.font.render(
            self.text,
            True,
            text_color
        )

        text_rect = text_surface.get_rect(
            center=rect.center
        )

        screen.blit(text_surface, text_rect)
