
import os

# =========================================================
# CYBERGUARD - GAME INFORMATION
# =========================================================

GAME_TITLE = "CYBERGUARD: ESCAPE THE DIGITAL WORLD"
GAME_VERSION = "1.0.0"

# =========================================================
# DISPLAY SETTINGS
# =========================================================

WINDOW_WIDTH = 1366
WINDOW_HEIGHT = 768

MIN_WIDTH = 1024
MIN_HEIGHT = 576

FPS = 60

FULLSCREEN = False
RESIZABLE = True

# =========================================================
# OFFICIAL BRAND COLOR PALETTE
# =========================================================

COLORS = {
    "white": (238, 238, 238),          # #EEEEEE
    "graphite": (77, 72, 71),          # #4D4847
    "red": (223, 6, 6),                # #DF0606
    "crimson": (122, 8, 9),            # #7A0809
    "background": (22, 4, 4),          # #160404

    # UI shades derived from official palette
    "panel": (77, 72, 71),
    "panel_light": (91, 84, 82),
    "muted": (175, 168, 166),
    "border": (122, 8, 9),
    "black": (12, 2, 2),
}

# =========================================================
# TYPOGRAPHY
# =========================================================

FONT_FILES = {
    "heading": "orbitron-bold.otf",
    "heading_medium": "orbitron-medium.otf",
    "body": "Rajdhani-Medium.ttf",
    "body_regular": "Rajdhani-Regular.ttf",
    "body_bold": "Rajdhani-Bold.ttf",
}

# =========================================================
# PLAYER SETTINGS
# =========================================================

PLAYER_SPEED = 300
PLAYER_JUMP_SPEED = 800
GRAVITY = 1800

PLAYER_START_X = 120
PLAYER_START_Y = 500

PLAYER_WIDTH = 54
PLAYER_HEIGHT = 100

# =========================================================
# GAMEPLAY SETTINGS
# =========================================================

DEFAULT_DIFFICULTY = "Normal"
DEFAULT_LIVES = 3

MAX_HEALTH = 5

INTERACTION_DISTANCE = 90

# =========================================================
# LEVEL SETTINGS
# =========================================================

TOTAL_LEVELS = 5

LEVEL_NAMES = [
    "Encrypted District",
    "Password Vault",
    "Phishing Trap",
    "Final Access Protocol",
    "Network Breach",
]

# =========================================================
# PROJECT PATHS
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

ASSETS_DIR = os.path.join(
    BASE_DIR,
    "assets"
)

BACKGROUNDS_DIR = os.path.join(
    ASSETS_DIR,
    "backgrounds"
)

CHARACTERS_DIR = os.path.join(
    ASSETS_DIR,
    "characters"
)

ENVIRONMENTS_DIR = os.path.join(
    ASSETS_DIR,
    "environments"
)

EFFECTS_DIR = os.path.join(
    ASSETS_DIR,
    "effects"
)

FONTS_DIR = os.path.join(
    ASSETS_DIR,
    "fonts"
)

ICONS_DIR = os.path.join(
    ASSETS_DIR,
    "icons"
)

OBJECTS_DIR = os.path.join(
    ASSETS_DIR,
    "objects"
)

AUDIO_DIR = os.path.join(
    BASE_DIR,
    "audio"
)

DATA_DIR = os.path.join(
    BASE_DIR,
    "data"
)

SAVE_FILE = os.path.join(
    DATA_DIR,
    "save.json"
)

# =========================================================
# EXISTING BRAND ASSETS
# =========================================================

MAIN_MENU_BACKGROUND = os.path.join(
    ENVIRONMENTS_DIR,
    "main menu.webp"
)

GAME_LOGO = os.path.join(
    ICONS_DIR,
    "logo.webp"
)

# =========================================================
# DIRECTORY VALIDATION
# =========================================================

REQUIRED_DIRECTORIES = [
    ASSETS_DIR,
    BACKGROUNDS_DIR,
    CHARACTERS_DIR,
    ENVIRONMENTS_DIR,
    EFFECTS_DIR,
    FONTS_DIR,
    ICONS_DIR,
    OBJECTS_DIR,
    AUDIO_DIR,
    DATA_DIR,
]

for directory in REQUIRED_DIRECTORIES:
    os.makedirs(
        directory,
        exist_ok=True
    )
