# main.py

import pygame

from core.game import Game
from scenes.main_menu import MainMenuScene


def main():
    game = Game()

    try:
        game.change_scene(MainMenuScene)
        game.run()

    except Exception as error:
        print(f"CYBERGUARD Error: {error}")
        raise

    finally:
        if pygame.get_init():
            pygame.quit()


if __name__ == "__main__":
    main()
