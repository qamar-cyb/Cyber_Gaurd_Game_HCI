
import pygame

from ui.theme import get_font


# CYBERGUARD palette
WHITE = (238, 238, 238)
GRAPHITE = (77, 72, 71)
DARK = (32, 27, 26)
RED = (223, 6, 6)
CRIMSON = (122, 8, 9)
MUTED = (145, 137, 134)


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
        self.pressed = False

        self.animation = 0.0
        self.press_animation = 0.0

        self.font = get_font(19, bold=True)

    # ------------------------------------------
    # INPUT
    # ------------------------------------------

    def handle_event(self, event):

        if not self.enabled:
            return

        if event.type == pygame.MOUSEMOTION:

            self.hovered = self.rect.collidepoint(event.pos)

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if self.rect.collidepoint(event.pos):

                    self.pressed = True
                    self.press_animation = 1.0

        elif event.type == pygame.MOUSEBUTTONUP:

            if event.button == 1:

                was_pressed = self.pressed
                self.pressed = False

                if was_pressed and self.rect.collidepoint(event.pos):

                    if self.callback:
                        self.callback()

    # ------------------------------------------
    # ANIMATION
    # ------------------------------------------

    def update(self, dt):

        dt = max(0.0, min(float(dt), 0.05))

        self.hovered = (
            self.enabled
            and self.rect.collidepoint(pygame.mouse.get_pos())
        )

        target = 1.0 if self.hovered else 0.0

        self.animation += (
            target - self.animation
        ) * min(1.0, dt * 10)

        self.press_animation = max(
            0.0,
            self.press_animation - dt * 5
        )

    # ------------------------------------------
    # DRAW
    # ------------------------------------------

    def draw(self, screen):

        rect = self.rect.copy()

        hover = self.animation

        if self.pressed:
            rect.y += 2

        if not self.enabled:

            background = (28, 24, 23)
            border = (67, 57, 55)
            text_color = (105, 97, 94)
            accent = (75, 24, 24)

        else:

            background = (
                int(DARK[0] + hover * 18),
                int(DARK[1] + hover * 5),
                int(DARK[2] + hover * 5)
            )

            border = (
                int(CRIMSON[0] + hover * 101),
                int(CRIMSON[1] - hover * 2),
                int(CRIMSON[2] - hover * 2)
            )

            text_color = WHITE
            accent = RED if hover > 0.05 else CRIMSON

        # Hover glow
        if self.enabled and hover > 0.02:

            glow_surface = pygame.Surface(
                (rect.width + 24, rect.height + 24),
                pygame.SRCALPHA
            )

            pygame.draw.rect(
                glow_surface,
                (223, 6, 6, int(hover * 25)),
                glow_surface.get_rect(),
                border_radius=12
            )

            screen.blit(
                glow_surface,
                (rect.x - 12, rect.y - 12)
            )

        # Main body
        pygame.draw.rect(
            screen,
            background,
            rect,
            border_radius=7
        )

        # Border
        pygame.draw.rect(
            screen,
            border,
            rect,
            width=1,
            border_radius=7
        )

        # Left red accent
        accent_height = int(
            rect.height * (0.42 + hover * 0.30)
        )

        accent_rect = pygame.Rect(
            rect.x + 3,
            rect.centery - accent_height // 2,
            3,
            accent_height
        )

        pygame.draw.rect(
            screen,
            accent,
            accent_rect,
            border_radius=2
        )

        # Small right-side indicator
        indicator_color = accent

        pygame.draw.circle(
            screen,
            indicator_color,
            (rect.right - 16, rect.centery),
            3
        )

        # Button text
        text_surface = self.font.render(
            self.text,
            True,
            text_color
        )

        text_rect = text_surface.get_rect(
            center=(
                rect.centerx,
                rect.centery
            )
        )

        screen.blit(
            text_surface,
            text_rect
        )
