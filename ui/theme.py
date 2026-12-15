
import os
import pygame
from functools import lru_cache

from settings import (
    BASE_DIR,
    COLORS,
)


# =========================================================
# CYBERGUARD - VISUAL IDENTITY
# =========================================================

# Official project palette
BG = (22, 4, 4)              # #160404
GRAPHITE = (77, 72, 71)      # #4D4847
GRAPHITE_LIGHT = (91, 84, 82)
RED = (223, 6, 6)            # #DF0606
CRIMSON = (122, 8, 9)        # #7A0809
WHITE = (238, 238, 238)      # #EEEEEE

MUTED = (185, 178, 176)
BORDER = CRIMSON
BLACK = (12, 2, 2)

# Compatibility aliases
CYAN = RED
PURPLE = CRIMSON
GREEN = RED
ORANGE = RED

# Use exact settings palette where available
BG = COLORS.get("background", BG)
GRAPHITE = COLORS.get("panel", GRAPHITE)
GRAPHITE_LIGHT = COLORS.get("panel_light", GRAPHITE_LIGHT)
RED = COLORS.get("red", RED)
CRIMSON = COLORS.get("crimson", CRIMSON)
WHITE = COLORS.get("white", WHITE)
MUTED = COLORS.get("muted", MUTED)
BORDER = COLORS.get("border", BORDER)


# =========================================================
# ASSET PATHS
# =========================================================

ASSETS_DIR = os.path.join(
    BASE_DIR,
    "assets",
)

FONT_DIR = os.path.join(
    ASSETS_DIR,
    "fonts",
)

BACKGROUND_PATH = os.path.join(
    ASSETS_DIR,
    "environments",
    "main menu.webp",
)

LOGO_PATH = os.path.join(
    ASSETS_DIR,
    "icons",
    "logo.webp",
)


# =========================================================
# FONT SYSTEM
# =========================================================

@lru_cache(maxsize=128)
def get_font(size, bold=False):
    """
    Loads and caches CYBERGUARD fonts.

    If the requested font file is unavailable,
    it falls back to a system font.
    """

    size = max(8, int(size))

    if bold:

        font_candidates = [
            "orbitron-bold.otf",
            "Orbitron-Bold.ttf",
            "Rajdhani-Bold.ttf",
            "rajdhani-bold.ttf",
        ]

    else:

        font_candidates = [
            "Rajdhani-Medium.ttf",
            "Rajdhani-Regular.ttf",
            "rajdhani-medium.ttf",
            "Manrope-Regular.ttf",
        ]

    for filename in font_candidates:

        font_path = os.path.join(
            FONT_DIR,
            filename,
        )

        if os.path.isfile(font_path):

            try:

                return pygame.font.Font(
                    font_path,
                    size,
                )

            except pygame.error:
                continue

    return pygame.font.SysFont(
        "bahnschrift",
        size,
        bold=bold,
    )


# =========================================================
# IMAGE LOADING
# =========================================================

@lru_cache(maxsize=32)
def load_image(path, alpha=True):
    """
    Loads an image once and caches it.
    """

    if not os.path.isfile(path):
        return None

    try:

        image = pygame.image.load(path)

        if alpha:
            return image.convert_alpha()

        return image.convert()

    except pygame.error:

        return None


def scale_image(image, size):
    """
    Smoothly scales an image.
    """

    if image is None:
        return None

    width = max(1, int(size[0]))
    height = max(1, int(size[1]))

    return pygame.transform.smoothscale(
        image,
        (width, height),
    )


def draw_image_contain(
    screen,
    image,
    rect,
):
    """
    Draws an image inside a rectangle
    without changing its aspect ratio.
    """

    if image is None:
        return

    source_width, source_height = image.get_size()

    scale = min(
        rect.width / source_width,
        rect.height / source_height,
    )

    target_width = int(source_width * scale)
    target_height = int(source_height * scale)

    scaled = scale_image(
        image,
        (target_width, target_height),
    )

    target_rect = scaled.get_rect(
        center=rect.center,
    )

    screen.blit(
        scaled,
        target_rect,
    )


def draw_image_cover(
    screen,
    image,
    rect,
):
    """
    Fills a rectangle with an image
    while preserving its aspect ratio.
    """

    if image is None:
        return

    source_width, source_height = image.get_size()

    scale = max(
        rect.width / source_width,
        rect.height / source_height,
    )

    target_width = int(source_width * scale)
    target_height = int(source_height * scale)

    scaled = scale_image(
        image,
        (target_width, target_height),
    )

    crop_x = (target_width - rect.width) // 2
    crop_y = (target_height - rect.height) // 2

    screen.blit(
        scaled,
        rect.topleft,
        pygame.Rect(
            crop_x,
            crop_y,
            rect.width,
            rect.height,
        ),
    )


# =========================================================
# BACKGROUND RENDERING
# =========================================================

def draw_background(
    screen,
    elapsed_time=0,
):
    """
    Draws the official CYBERGUARD main menu background.
    """

    width, height = screen.get_size()

    background = load_image(
        BACKGROUND_PATH,
        alpha=False,
    )

    if background is not None:

        draw_image_cover(
            screen,
            background,
            pygame.Rect(
                0,
                0,
                width,
                height,
            ),
        )

    else:

        screen.fill(BG)

    # Cinematic dark overlay
    overlay = pygame.Surface(
        (width, height),
        pygame.SRCALPHA,
    )

    overlay.fill(
        (22, 4, 4, 115),
    )

    screen.blit(
        overlay,
        (0, 0),
    )

    # Subtle left-side darkening
    left_shade = pygame.Surface(
        (width, height),
        pygame.SRCALPHA,
    )

    pygame.draw.rect(
        left_shade,
        (12, 2, 2, 65),
        pygame.Rect(
            0,
            0,
            int(width * 0.48),
            height,
        ),
    )

    screen.blit(
        left_shade,
        (0, 0),
    )


# =========================================================
# TEXT RENDERING
# =========================================================

def draw_text(
    screen,
    text,
    size,
    color,
    position,
    center=True,
    bold=False,
    alpha=255,
):
    """
    Renders text using the CYBERGUARD font system.
    """

    font = get_font(
        size,
        bold,
    )

    text_surface = font.render(
        str(text),
        True,
        color,
    )

    if alpha < 255:

        text_surface.set_alpha(
            max(0, min(255, int(alpha))),
        )

    if center:

        text_rect = text_surface.get_rect(
            center=position,
        )

    else:

        text_rect = text_surface.get_rect(
            topleft=position,
        )

    screen.blit(
        text_surface,
        text_rect,
    )

    return text_rect


def draw_multiline_text(
    screen,
    lines,
    size,
    color,
    position,
    line_spacing=8,
    center=True,
    bold=False,
):
    """
    Draws multiple lines of text.
    """

    x, y = position

    font = get_font(
        size,
        bold,
    )

    rendered_lines = [
        font.render(
            str(line),
            True,
            color,
        )
        for line in lines
    ]

    total_height = sum(
        line.get_height()
        for line in rendered_lines
    )

    total_height += max(
        0,
        len(rendered_lines) - 1,
    ) * line_spacing

    current_y = y - total_height // 2 if center else y

    for surface in rendered_lines:

        if center:

            rect = surface.get_rect(
                centerx=x,
                top=current_y,
            )

        else:

            rect = surface.get_rect(
                topleft=(x, current_y),
            )

        screen.blit(
            surface,
            rect,
        )

        current_y += (
            surface.get_height() + line_spacing
        )


# =========================================================
# PANEL RENDERING
# =========================================================

def draw_panel(
    screen,
    rect,
    color=None,
    border_color=None,
    border_width=2,
    radius=8,
):
    """
    Draws a dark industrial interface panel.
    """

    if color is None:
        color = GRAPHITE

    if border_color is None:
        border_color = BORDER

    panel = pygame.Surface(
        (rect.width, rect.height),
        pygame.SRCALPHA,
    )

    pygame.draw.rect(
        panel,
        (*color[:3], 242),
        panel.get_rect(),
        border_radius=radius,
    )

    pygame.draw.rect(
        panel,
        (*border_color[:3], 245),
        panel.get_rect(),
        width=border_width,
        border_radius=radius,
    )

    # Subtle top highlight
    if rect.width > 24:

        pygame.draw.line(
            panel,
            (238, 238, 238, 35),
            (12, 2),
            (rect.width - 12, 2),
            1,
        )

    screen.blit(
        panel,
        rect.topleft,
    )


# =========================================================
# SECTION LABEL
# =========================================================

def draw_section_label(
    screen,
    text,
    position,
):

    draw_text(
        screen,
        str(text).upper(),
        13,
        RED,
        position,
        center=False,
        bold=True,
    )


# =========================================================
# DIVIDER
# =========================================================

def draw_divider(
    screen,
    start,
    end,
    color=None,
    width=2,
):

    if color is None:
        color = CRIMSON

    pygame.draw.line(
        screen,
        color,
        start,
        end,
        width,
    )


# =========================================================
# STATUS INDICATOR
# =========================================================

def draw_status_indicator(
    screen,
    position,
    text,
    active=True,
):

    x, y = position

    indicator_color = RED if active else MUTED

    pygame.draw.circle(
        screen,
        indicator_color,
        (x, y),
        5,
    )

    draw_text(
        screen,
        text.upper(),
        13,
        indicator_color,
        (x + 15, y),
        center=False,
        bold=True,
    )


# =========================================================
# PROGRESS BAR
# =========================================================

def draw_progress_bar(
    screen,
    rect,
    progress,
    background_color=None,
    fill_color=None,
):

    if background_color is None:
        background_color = BG

    if fill_color is None:
        fill_color = RED

    progress = max(
        0.0,
        min(1.0, float(progress)),
    )

    pygame.draw.rect(
        screen,
        background_color,
        rect,
        border_radius=4,
    )

    fill_width = int(
        rect.width * progress
    )

    if fill_width > 0:

        fill_rect = pygame.Rect(
            rect.x,
            rect.y,
            fill_width,
            rect.height,
        )

        pygame.draw.rect(
            screen,
            fill_color,
            fill_rect,
            border_radius=4,
        )

    pygame.draw.rect(
        screen,
        CRIMSON,
        rect,
        width=1,
        border_radius=4,
    )


# =========================================================
# BUTTON SUPPORT COLORS
# =========================================================

def get_button_colors(
    hovered=False,
    pressed=False,
    enabled=True,
):

    if not enabled:

        return (
            (48, 44, 43),
            (91, 83, 81),
            (145, 137, 134),
        )

    if pressed:

        return (
            CRIMSON,
            RED,
            WHITE,
        )

    if hovered:

        return (
            (105, 18, 18),
            RED,
            WHITE,
        )

    return (
        GRAPHITE,
        GRAPHITE_LIGHT,
        WHITE,
    )


# =========================================================
# SCREEN FADE EFFECT
# =========================================================

def draw_fade(
    screen,
    alpha,
    color=None,
):

    if color is None:
        color = BLACK

    alpha = max(
        0,
        min(255, int(alpha)),
    )

    overlay = pygame.Surface(
        screen.get_size(),
        pygame.SRCALPHA,
    )

    overlay.fill(
        (*color[:3], alpha),
    )

    screen.blit(
        overlay,
        (0, 0),
    )
