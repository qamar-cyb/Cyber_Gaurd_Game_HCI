
# ui/theme.py

import os
import math
import pygame

from functools import lru_cache
from settings import COLORS, BASE_DIR


# --------------------------------------------------
# PREMIUM CYBERGUARD COLOR SYSTEM
# --------------------------------------------------

BG_TOP = (8, 13, 27)
BG_BOTTOM = (15, 24, 43)

CYAN = (54, 214, 245)
PURPLE = (153, 92, 255)
WHITE = (234, 242, 255)
MUTED = (137, 157, 187)

FONT_DIR = os.path.join(BASE_DIR, "assets", "fonts")


# --------------------------------------------------
# GAMING FONT LOADER
# --------------------------------------------------

FONT_FILES = {
    "bold": [
        "Orbitron-Bold.ttf",
        "Rajdhani-Bold.ttf",
        "Exo2-Bold.ttf",
    ],
    "regular": [
        "Rajdhani-Medium.ttf",
        "Exo2-Medium.ttf",
        "Orbitron-Regular.ttf",
    ],
}


@lru_cache(maxsize=64)
def get_font(size, bold=False):

    weight = "bold" if bold else "regular"

    # Prefer custom gaming fonts inside assets/fonts
    for filename in FONT_FILES[weight]:

        path = os.path.join(FONT_DIR, filename)

        if os.path.exists(path):
            return pygame.font.Font(path, size)

    # Try installed gaming fonts
    candidates = (
        ["orbitron", "rajdhani", "exo 2", "bahnschrift", "agency fb"]
        if bold
        else ["rajdhani", "exo 2", "bahnschrift", "orbitron"]
    )

    for family in candidates:

        font_path = pygame.font.match_font(family)

        if font_path:
            return pygame.font.Font(font_path, size)

    # Final fallback
    return pygame.font.SysFont("arial", size, bold=bold)


# --------------------------------------------------
# GRADIENT BACKGROUND
# --------------------------------------------------

def draw_gradient(screen):

    width, height = screen.get_size()

    gradient = pygame.Surface((1, height))

    for y in range(height):

        t = y / max(1, height - 1)

        color = tuple(
            int(BG_TOP[i] * (1 - t) + BG_BOTTOM[i] * t)
            for i in range(3)
        )

        pygame.draw.line(
            gradient,
            color,
            (0, y),
            (1, y)
        )

    scaled = pygame.transform.scale(
        gradient,
        (width, height)
    )

    screen.blit(scaled, (0, 0))


# --------------------------------------------------
# ANIMATED CYBER BACKGROUND
# --------------------------------------------------

def draw_background(screen, elapsed_time=0):

    width, height = screen.get_size()

    draw_gradient(screen)

    # Animated grid
    grid_size = 55
    offset = int(elapsed_time * 13) % grid_size

    grid_surface = pygame.Surface(
        (width, height),
        pygame.SRCALPHA
    )

    for x in range(-grid_size, width + grid_size, grid_size):

        pygame.draw.line(
            grid_surface,
            (48, 100, 145, 35),
            (x + offset, 0),
            (x + offset, height),
            1
        )

    for y in range(-grid_size, height + grid_size, grid_size):

        pygame.draw.line(
            grid_surface,
            (48, 100, 145, 35),
            (0, y + offset),
            (width, y + offset),
            1
        )

    screen.blit(grid_surface, (0, 0))

    # Animated glow
    glow = pygame.Surface(
        (width, height),
        pygame.SRCALPHA
    )

    pulse = 0.5 + 0.5 * math.sin(elapsed_time * 1.5)

    pygame.draw.circle(
        glow,
        (30, 180, 230, 18),
        (int(width * 0.83), int(height * 0.25)),
        int(180 + pulse * 35)
    )

    pygame.draw.circle(
        glow,
        (125, 55, 220, 17),
        (int(width * 0.15), int(height * 0.80)),
        int(160 + pulse * 25)
    )

    screen.blit(glow, (0, 0))

    # Decorative corner lines
    accent = (40, 120, 165)

    pygame.draw.line(
        screen, accent,
        (35, 35), (135, 35), 2
    )

    pygame.draw.line(
        screen, accent,
        (35, 35), (35, 100), 2
    )

    pygame.draw.line(
        screen, accent,
        (width - 35, height - 35),
        (width - 135, height - 35), 2
    )

    pygame.draw.line(
        screen, accent,
        (width - 35, height - 35),
        (width - 35, height - 100), 2
    )


# --------------------------------------------------
# TEXT RENDERING
# --------------------------------------------------

def draw_text(
    screen,
    text,
    size,
    color,
    position,
    center=True,
    bold=False,
    alpha=255
):

    font = get_font(size, bold)

    text_surface = font.render(
        str(text),
        True,
        color
    )

    if alpha < 255:
        text_surface.set_alpha(alpha)

    text_rect = text_surface.get_rect()

    if center:
        text_rect.center = position
    else:
        text_rect.topleft = position

    screen.blit(text_surface, text_rect)

    return text_rect


# --------------------------------------------------
# GLASS STYLE PANEL
# --------------------------------------------------

def draw_panel(
    screen,
    rect,
    color=None,
    border_color=None
):

    if color is None:
        color = (17, 29, 49)

    if border_color is None:
        border_color = (45, 82, 115)

    panel = pygame.Surface(
        (rect.width, rect.height),
        pygame.SRCALPHA
    )

    pygame.draw.rect(
        panel,
        (*color[:3], 225),
        panel.get_rect(),
        border_radius=16
    )

    pygame.draw.rect(
        panel,
        (*border_color[:3], 190),
        panel.get_rect(),
        width=1,
        border_radius=16
    )

    screen.blit(panel, rect.topleft)


# --------------------------------------------------
# SMALL SECTION LABEL
# --------------------------------------------------

def draw_section_label(screen, text, position):

    draw_text(
        screen,
        text.upper(),
        12,
        CYAN,
        position,
        bold=True
    )
