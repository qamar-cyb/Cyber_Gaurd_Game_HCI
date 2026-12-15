# core/game.py

import pygame

from settings import (
    GAME_TITLE,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    MIN_WIDTH,
    MIN_HEIGHT,
    FPS,
    FULLSCREEN,
    RESIZABLE,
)

from core.scene_manager import SceneManager
from core.asset_manager import AssetManager


class Game:

    def __init__(self):
        pygame.init()
        pygame.font.init()

        self.running = True
        self.clock = pygame.time.Clock()
        self.dt = 0.0

        self.windowed_size = (WINDOW_WIDTH, WINDOW_HEIGHT)
        self.fullscreen = False

        self.asset_manager = AssetManager()

        self._create_window()

        pygame.display.set_caption(GAME_TITLE)

        self.scene_manager = SceneManager(self)

        if FULLSCREEN:
            self.toggle_fullscreen()

    def _create_window(self):
        """Create the game window."""

        flags = pygame.RESIZABLE if RESIZABLE else 0

        self.screen = pygame.display.set_mode(
            self.windowed_size,
            flags
        )

    def change_scene(self, scene_class):
        """Change the active game scene."""

        self.scene_manager.change_scene(scene_class)

    def toggle_fullscreen(self):
        """Switch between windowed and fullscreen modes."""

        if not self.fullscreen:
            self.windowed_size = self.screen.get_size()

            self.screen = pygame.display.set_mode(
                (0, 0),
                pygame.FULLSCREEN
            )

            self.fullscreen = True

        else:
            flags = pygame.RESIZABLE if RESIZABLE else 0

            self.screen = pygame.display.set_mode(
                self.windowed_size,
                flags
            )

            self.fullscreen = False

    def handle_event(self, event):
        """Handle global game events."""

        if event.type == pygame.QUIT:
            self.running = False
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F11:
                self.toggle_fullscreen()

            elif event.key == pygame.K_ESCAPE and self.fullscreen:
                self.toggle_fullscreen()

        if event.type == pygame.VIDEORESIZE and not self.fullscreen:
            width = max(MIN_WIDTH, event.w)
            height = max(MIN_HEIGHT, event.h)

            self.windowed_size = (width, height)

            self.screen = pygame.display.set_mode(
                self.windowed_size,
                pygame.RESIZABLE
            )

        self.scene_manager.handle_event(event)

    def update(self):
        """Update the active scene."""

        self.dt = min(
            self.clock.tick(FPS) / 1000.0,
            0.05
        )

        self.scene_manager.update(self.dt)

    def draw(self):
        """Render the active scene."""

        self.scene_manager.draw(self.screen)
        pygame.display.flip()

    def run(self):
        """Start the main game loop."""

        while self.running:

            for event in pygame.event.get():
                self.handle_event(event)

            if not self.running:
                break

            self.update()
            self.draw()

        self.shutdown()

    def shutdown(self):
        """Clean up game resources."""

        self.scene_manager.clear_scene()
        self.asset_manager.clear_cache()

        pygame.quit()
