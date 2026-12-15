
# main.py

from core.game import Game

from scenes.main_menu import MainMenuScene


def main():

    game = Game()

    game.change_scene(MainMenuScene)

    game.run()


if __name__ == "__main__":
    main()
