
# core/game.py

import pygame

from settings import (
    GAME_TITLE,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    MIN_WIDTH,
    MIN_HEIGHT,
    FPS,
    RESIZABLE
)

from core.scene_manager import SceneManager


class Game:

    def __init__(self):

        pygame.init()
        pygame.font.init()

        self.windowed_size = (WINDOW_WIDTH, WINDOW_HEIGHT)
        self.fullscreen = False

        flags = pygame.RESIZABLE if RESIZABLE else 0

        self.screen = pygame.display.set_mode(
            self.windowed_size,
            flags
        )

        pygame.display.set_caption(GAME_TITLE)

        self.clock = pygame.time.Clock()

        self.running = True
        self.dt = 0

        self.scene_manager = SceneManager(self)

    def change_scene(self, scene_class):
        self.scene_manager.change_scene(scene_class)

    def toggle_fullscreen(self):

        if not self.fullscreen:

            self.windowed_size = self.screen.get_size()

            self.screen = pygame.display.set_mode(
                (0, 0),
                pygame.FULLSCREEN
            )

            self.fullscreen = True

        else:

            self.screen = pygame.display.set_mode(
                self.windowed_size,
                pygame.RESIZABLE
            )

            self.fullscreen = False

    def handle_event(self, event):

        if event.type == pygame.QUIT:
            self.running = False
            return

        if event.type == pygame.VIDEORESIZE and not self.fullscreen:

            width = max(MIN_WIDTH, event.w)
            height = max(MIN_HEIGHT, event.h)

            self.windowed_size = (width, height)

            self.screen = pygame.display.set_mode(
                self.windowed_size,
                pygame.RESIZABLE
            )

        self.scene_manager.handle_event(event)

    def run(self):

        while self.running:

            self.dt = min(
                self.clock.tick(FPS) / 1000.0,
                0.05
            )

            for event in pygame.event.get():
                self.handle_event(event)

            self.scene_manager.update(self.dt)

            self.scene_manager.draw(self.screen)

            pygame.display.flip()

        pygame.quit()
