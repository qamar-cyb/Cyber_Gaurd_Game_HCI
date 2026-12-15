
import pygame


class BaseScene:
    """
    Base class for all CYBERGUARD game scenes.

    Every scene inherits this class.

    Scene lifecycle:
        1. __init__()
        2. on_enter()
        3. handle_event()
        4. update()
        5. draw()
        6. on_exit()
    """

    def __init__(self, game):

        self.game = game

        # Reference to the game's display surface
        self.screen = game.screen

        # Scene state
        self.active = False
        self.paused = False

        # Scene timing
        self.elapsed_time = 0.0

    # =====================================================
    # SCENE LIFECYCLE
    # =====================================================

    def on_enter(self):
        """
        Called when this scene becomes active.

        Use this method to:
        - Load scene-specific resources.
        - Reset scene state.
        - Start scene music.
        - Initialize gameplay objects.
        """

        self.active = True

    def on_exit(self):
        """
        Called when this scene is closed.

        Use this method to:
        - Stop scene-specific sounds.
        - Release temporary resources.
        - Save scene progress if required.
        """

        self.active = False

    # =====================================================
    # EVENT HANDLING
    # =====================================================

    def handle_event(self, event):
        """
        Receives Pygame events.

        Examples:
        - Keyboard input.
        - Mouse clicks.
        - Window events.
        """

        pass

    # =====================================================
    # UPDATE
    # =====================================================

    def update(self, dt):
        """
        Updates scene logic.

        Args:
            dt: Delta time in seconds.

        Every subclass should call this method
        if it overrides update().
        """

        if not self.active:
            return

        if self.paused:
            return

        dt = max(
            0.0,
            min(float(dt), 0.05)
        )

        self.elapsed_time += dt

    # =====================================================
    # RENDERING
    # =====================================================

    def draw(self, screen):
        """
        Draws the scene.

        Args:
            screen: Current Pygame display surface.
        """

        self.screen = screen

    # =====================================================
    # PAUSE CONTROL
    # =====================================================

    def pause(self):

        self.paused = True

    def resume(self):

        self.paused = False

    # =====================================================
    # SCENE NAVIGATION
    # =====================================================

    def change_scene(self, scene_class):
        """
        Requests a scene change through the Game object.
        """

        self.game.change_scene(scene_class)

    # =====================================================
    # SCREEN INFORMATION
    # =====================================================

    def get_screen_size(self):

        return self.screen.get_size()

    def get_screen_center(self):

        width, height = self.get_screen_size()

        return (
            width // 2,
            height // 2
        )

    # =====================================================
    # CLEANUP
    # =====================================================

    def cleanup(self):
        """
        Optional cleanup hook for subclasses.
        """

        pass
