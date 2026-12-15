
import os
import pygame

from settings import (
    ASSETS_DIR,
    BACKGROUNDS_DIR,
    CHARACTERS_DIR,
    ENVIRONMENTS_DIR,
    EFFECTS_DIR,
    FONTS_DIR,
    ICONS_DIR,
    OBJECTS_DIR,
    AUDIO_DIR,
    FONT_FILES,
    MAIN_MENU_BACKGROUND,
    GAME_LOGO,
)


class AssetManager:
    """
    Central asset manager for CYBERGUARD.

    Responsibilities:
    - Load and cache images.
    - Load and cache fonts.
    - Load and cache sound effects.
    - Manage background music.
    - Handle missing or invalid assets safely.
    """

    def __init__(self):

        self.images = {}
        self.fonts = {}
        self.sounds = {}

        self.music_volume = 0.5
        self.sound_volume = 0.7

        self.current_music = None

        self._validate_directories()

    # =====================================================
    # DIRECTORY VALIDATION
    # =====================================================

    @staticmethod
    def _validate_directories():

        directories = [
            ASSETS_DIR,
            BACKGROUNDS_DIR,
            CHARACTERS_DIR,
            ENVIRONMENTS_DIR,
            EFFECTS_DIR,
            FONTS_DIR,
            ICONS_DIR,
            OBJECTS_DIR,
            AUDIO_DIR,
        ]

        for directory in directories:

            os.makedirs(
                directory,
                exist_ok=True,
            )

    # =====================================================
    # PATH RESOLUTION
    # =====================================================

    @staticmethod
    def resolve_path(path):

        if os.path.isabs(path):
            return path

        return os.path.abspath(path)

    # =====================================================
    # IMAGE LOADING
    # =====================================================

    def load_image(
        self,
        path,
        alpha=True,
        scale=None,
    ):
        """
        Loads an image and caches it.

        Args:
            path: Image path.
            alpha: Use convert_alpha when True.
            scale: Optional (width, height) tuple.

        Returns:
            pygame.Surface or None.
        """

        full_path = self.resolve_path(path)

        cache_key = (
            full_path,
            alpha,
            tuple(scale) if scale else None,
        )

        if cache_key in self.images:
            return self.images[cache_key]

        if not os.path.isfile(full_path):

            print(
                f"[ASSET WARNING] Image not found: {full_path}"
            )

            return None

        try:

            image = pygame.image.load(full_path)

            if pygame.display.get_surface():

                if alpha:
                    image = image.convert_alpha()
                else:
                    image = image.convert()

            if scale is not None:

                width = max(1, int(scale[0]))
                height = max(1, int(scale[1]))

                image = pygame.transform.smoothscale(
                    image,
                    (width, height),
                )

            self.images[cache_key] = image

            return image

        except (pygame.error, OSError) as error:

            print(
                f"[ASSET ERROR] Could not load image: {full_path}"
            )

            print(error)

            return None

    # =====================================================
    # IMAGE SHORTCUTS
    # =====================================================

    def load_background(self, filename):

        path = os.path.join(
            BACKGROUNDS_DIR,
            filename,
        )

        return self.load_image(
            path,
            alpha=False,
        )

    def load_character(self, filename):

        path = os.path.join(
            CHARACTERS_DIR,
            filename,
        )

        return self.load_image(path)

    def load_environment(self, filename):

        path = os.path.join(
            ENVIRONMENTS_DIR,
            filename,
        )

        return self.load_image(
            path,
            alpha=False,
        )

    def load_effect(self, filename):

        path = os.path.join(
            EFFECTS_DIR,
            filename,
        )

        return self.load_image(path)

    def load_icon(self, filename):

        path = os.path.join(
            ICONS_DIR,
            filename,
        )

        return self.load_image(path)

    def load_object(self, filename):

        path = os.path.join(
            OBJECTS_DIR,
            filename,
        )

        return self.load_image(path)

    # =====================================================
    # ORIGINAL BRAND ASSETS
    # =====================================================

    def load_main_menu_background(self):

        return self.load_image(
            MAIN_MENU_BACKGROUND,
            alpha=False,
        )

    def load_game_logo(self):

        return self.load_image(
            GAME_LOGO,
            alpha=True,
        )

    # =====================================================
    # FONT LOADING
    # =====================================================

    def load_font(
        self,
        path,
        size,
    ):
        """
        Loads and caches a custom font.

        Falls back to the system font if
        the custom font is unavailable.
        """

        size = max(8, int(size))

        full_path = self.resolve_path(path)

        cache_key = (
            full_path,
            size,
        )

        if cache_key in self.fonts:
            return self.fonts[cache_key]

        try:

            if os.path.isfile(full_path):

                font = pygame.font.Font(
                    full_path,
                    size,
                )

            else:

                print(
                    f"[ASSET WARNING] Font not found: {full_path}"
                )

                font = pygame.font.SysFont(
                    "bahnschrift",
                    size,
                )

            self.fonts[cache_key] = font

            return font

        except (pygame.error, OSError) as error:

            print(
                f"[ASSET ERROR] Could not load font: {full_path}"
            )

            print(error)

            return pygame.font.SysFont(
                "bahnschrift",
                size,
            )

    def get_font(
        self,
        font_type="body",
        size=24,
    ):
        """
        Loads a font using FONT_FILES from settings.py.

        Available types:
        heading
        heading_medium
        body
        body_regular
        body_bold
        """

        filename = FONT_FILES.get(
            font_type,
            FONT_FILES["body"],
        )

        path = os.path.join(
            FONTS_DIR,
            filename,
        )

        return self.load_font(
            path,
            size,
        )

    # =====================================================
    # SOUND EFFECTS
    # =====================================================

    def load_sound(self, filename):
        """
        Loads and caches an audio effect.
        """

        if not pygame.mixer.get_init():

            print(
                "[AUDIO WARNING] Pygame mixer is not initialized."
            )

            return None

        path = os.path.join(
            AUDIO_DIR,
            filename,
        )

        full_path = self.resolve_path(path)

        if full_path in self.sounds:
            return self.sounds[full_path]

        if not os.path.isfile(full_path):

            print(
                f"[AUDIO WARNING] Sound not found: {full_path}"
            )

            return None

        try:

            sound = pygame.mixer.Sound(full_path)

            sound.set_volume(
                self.sound_volume,
            )

            self.sounds[full_path] = sound

            return sound

        except (pygame.error, OSError) as error:

            print(
                f"[AUDIO ERROR] Could not load sound: {full_path}"
            )

            print(error)

            return None

    def play_sound(self, filename):

        sound = self.load_sound(filename)

        if sound is not None:

            sound.set_volume(
                self.sound_volume,
            )

            sound.play()

    def set_sound_volume(self, volume):

        self.sound_volume = max(
            0.0,
            min(1.0, float(volume)),
        )

        for sound in self.sounds.values():

            sound.set_volume(
                self.sound_volume,
            )

    # =====================================================
    # BACKGROUND MUSIC
    # =====================================================

    def play_music(
        self,
        filename,
        loops=-1,
        fade_ms=1000,
    ):
        """
        Plays background music.

        loops=-1 means continuous playback.
        """

        if not pygame.mixer.get_init():
            return False

        path = os.path.join(
            AUDIO_DIR,
            filename,
        )

        full_path = self.resolve_path(path)

        if not os.path.isfile(full_path):

            print(
                f"[AUDIO WARNING] Music not found: {full_path}"
            )

            return False

        try:

            pygame.mixer.music.load(full_path)

            pygame.mixer.music.set_volume(
                self.music_volume,
            )

            pygame.mixer.music.play(
                loops,
                fade_ms=max(0, int(fade_ms)),
            )

            self.current_music = full_path

            return True

        except (pygame.error, OSError) as error:

            print(
                f"[AUDIO ERROR] Could not play music: {full_path}"
            )

            print(error)

            return False

    def stop_music(self, fade_ms=500):

        if pygame.mixer.get_init():

            if fade_ms > 0:
                pygame.mixer.music.fadeout(
                    int(fade_ms)
                )
            else:
                pygame.mixer.music.stop()

        self.current_music = None

    def pause_music(self):

        if pygame.mixer.get_init():
            pygame.mixer.music.pause()

    def resume_music(self):

        if pygame.mixer.get_init():
            pygame.mixer.music.unpause()

    def set_music_volume(self, volume):

        self.music_volume = max(
            0.0,
            min(1.0, float(volume)),
        )

        if pygame.mixer.get_init():

            pygame.mixer.music.set_volume(
                self.music_volume,
            )

    # =====================================================
    # CACHE MANAGEMENT
    # =====================================================

    def clear_image_cache(self):
        self.images.clear()

    def clear_font_cache(self):
        self.fonts.clear()

    def clear_sound_cache(self):
        self.sounds.clear()

    def clear_all(self):

        self.images.clear()
        self.fonts.clear()
        self.sounds.clear()

    # =====================================================
    # ASSET INFORMATION
    # =====================================================

    def get_loaded_asset_counts(self):

        return {
            "images": len(self.images),
            "fonts": len(self.fonts),
            "sounds": len(self.sounds),
        }

    def print_asset_report(self):

        counts = self.get_loaded_asset_counts()

        print("\n========== CYBERGUARD ASSET REPORT ==========")

        print(
            f"Loaded Images: {counts['images']}"
        )

        print(
            f"Loaded Fonts: {counts['fonts']}"
        )

        print(
            f"Loaded Sounds: {counts['sounds']}"
        )

        print("=============================================\n")
