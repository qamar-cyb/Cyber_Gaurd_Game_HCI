
# core/scene_manager.py

class SceneManager:

    def __init__(self, game):
        self.game = game
        self.current_scene = None

    def change_scene(self, scene_class):

        if self.current_scene is not None:
            self.current_scene.on_exit()

        self.current_scene = scene_class(self.game)

        self.current_scene.on_enter()

    def handle_event(self, event):

        if self.current_scene:
            self.current_scene.handle_event(event)

    def update(self, dt):

        if self.current_scene:
            self.current_scene.update(dt)

    def draw(self, screen):

        if self.current_scene:
            self.current_scene.draw(screen)
