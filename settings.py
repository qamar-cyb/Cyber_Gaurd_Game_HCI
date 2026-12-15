
# settings.py

import os

# Project information
GAME_TITLE = "CYBERGUARD: ESCAPE THE DIGITAL WORLD"
GAME_VERSION = "1.0.0"

# Display settings
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

MIN_WIDTH = 960
MIN_HEIGHT = 540

FPS = 60
FULLSCREEN = False
RESIZABLE = True

# Game colors
COLORS = {
    "background": (12, 18, 32),
    "panel": (22, 34, 54),
    "panel_light": (30, 46, 70),
    "cyan": (54, 214, 245),
    "blue": (54, 120, 255),
    "purple": (153, 92, 255),
    "green": (66, 230, 164),
    "orange": (255, 170, 69),
    "red": (255, 93, 112),
    "white": (234, 242, 255),
    "muted": (145, 163, 190),
    "border": (48, 72, 105),
}

# Player settings
PLAYER_SPEED = 300
PLAYER_JUMP_SPEED = 650
GRAVITY = 1800

# Game settings
DEFAULT_DIFFICULTY = "Normal"
DEFAULT_LIVES = 3

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ASSETS_DIR = os.path.join(BASE_DIR, "assets")
AUDIO_DIR = os.path.join(BASE_DIR, "audio")
DATA_DIR = os.path.join(BASE_DIR, "data")

SAVE_FILE = os.path.join(DATA_DIR, "save.json")

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)
