
# core/base_scene.py

class BaseScene:

    def __init__(self, game):
        self.game = game
        self.screen = game.screen

    def on_enter(self):
        """Called when scene becomes active."""
        pass

    def on_exit(self):
        """Called when scene is closed."""
        pass

    def handle_event(self, event):
        """Handle keyboard and mouse events."""
        pass

    def update(self, dt):
        """Update scene logic."""
        pass

    def draw(self, screen):
        """Render scene."""
        pass
