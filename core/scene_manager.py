# core/scene_manager.py

class SceneManager:
    """
    Handles scene switching and delegates game events,
    updates, and rendering to the active scene.
    """

    def __init__(self, game):
        self.game = game
        self.current_scene = None

    def change_scene(self, scene_class):
        """Switch from the current scene to a new scene."""

        if self.current_scene is not None:
            self.current_scene.on_exit()

            if hasattr(self.current_scene, "cleanup"):
                self.current_scene.cleanup()

        new_scene = scene_class(self.game)

        self.current_scene = new_scene
        self.current_scene.on_enter()

    def handle_event(self, event):
        """Send events to the active scene."""

        if self.current_scene is not None:
            self.current_scene.handle_event(event)

    def update(self, dt):
        """Update the active scene."""

        if self.current_scene is not None:
            self.current_scene.update(dt)

    def draw(self, screen):
        """Draw the active scene."""

        if self.current_scene is not None:
            self.current_scene.draw(screen)

    def get_current_scene(self):
        """Return the currently active scene."""

        return self.current_scene

    def has_active_scene(self):
        """Check whether a scene is currently active."""

        return self.current_scene is not None

    def clear_scene(self):
        """Close and remove the current scene."""

        if self.current_scene is not None:
            self.current_scene.on_exit()

            if hasattr(self.current_scene, "cleanup"):
                self.current_scene.cleanup()

            self.current_scene = None
