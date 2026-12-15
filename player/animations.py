
# player/animations.py

import pygame


class PlayerAnimations:
    """
    Animation controller for the CYBERGUARD player.

    Supports separate frame sequences for:
    idle, run, jump, fall and damage.

    Sprite frames are supplied by the asset-loading system.
    """

    ANIMATION_SPEEDS = {
        "idle": 5.0,
        "run": 12.0,
        "jump": 8.0,
        "fall": 8.0,
        "damage": 10.0,
    }

    LOOPING_STATES = {
        "idle",
        "run",
        "fall",
    }

    def __init__(self, frame_width=None, frame_height=None):

        self.animations = {}

        self.current_animation = "idle"
        self.current_frame = 0

        self.animation_timer = 0.0
        self.animation_speed = self.ANIMATION_SPEEDS["idle"]

        self.frame_width = frame_width
        self.frame_height = frame_height

        self.facing_right = True
        self.finished = False

        self.sprite_cache = {}

    # --------------------------------------------------
    # REGISTER ANIMATIONS
    # --------------------------------------------------

    def add_animation(
        self,
        name,
        frames,
        speed=None,
        loop=None,
    ):
        """
        Register an animation using a list of pygame surfaces.

        Example:
            add_animation("idle", idle_frames)
        """

        if not isinstance(frames, (list, tuple)):
            raise TypeError("Animation frames must be a list or tuple.")

        valid_frames = [
            frame for frame in frames
            if isinstance(frame, pygame.Surface)
        ]

        if not valid_frames:
            raise ValueError(
                f"Animation '{name}' has no valid image frames."
            )

        if loop is None:
            loop = name in self.LOOPING_STATES

        self.animations[name] = {
            "frames": valid_frames,
            "speed": (
                float(speed)
                if speed is not None
                else self.ANIMATION_SPEEDS.get(name, 8.0)
            ),
            "loop": bool(loop),
        }

        # Invalidate cached scaled frames for this animation.
        self.sprite_cache = {
            key: value
            for key, value in self.sprite_cache.items()
            if key[0] != name
        }

    # --------------------------------------------------
    # CHANGE ANIMATION
    # --------------------------------------------------

    def set_animation(self, name, force=False):

        if name not in self.animations:
            return False

        if self.current_animation == name and not force:
            return False

        self.current_animation = name
        self.current_frame = 0
        self.animation_timer = 0.0
        self.finished = False

        self.animation_speed = self.animations[name]["speed"]

        return True

    # --------------------------------------------------
    # UPDATE ANIMATION
    # --------------------------------------------------

    def update(self, dt):

        animation = self.animations.get(
            self.current_animation
        )

        if animation is None or self.finished:
            return

        frames = animation["frames"]

        if len(frames) <= 1:
            return

        dt = max(0.0, min(float(dt), 0.05))

        self.animation_timer += dt

        frame_duration = 1.0 / max(
            0.1,
            self.animation_speed,
        )

        while self.animation_timer >= frame_duration:

            self.animation_timer -= frame_duration
            self.current_frame += 1

            if self.current_frame >= len(frames):

                if animation["loop"]:
                    self.current_frame = 0

                else:
                    self.current_frame = len(frames) - 1
                    self.finished = True
                    break

    # --------------------------------------------------
    # PLAYER STATE
    # --------------------------------------------------

    def update_from_player(self, player, dt):

        if not player.alive:
            return

        if player.invulnerable:
            self.set_animation("damage")

        elif player.movement.is_jumping():
            self.set_animation("jump")

        elif player.movement.is_falling():
            self.set_animation("fall")

        elif player.movement.is_moving():
            self.set_animation("run")

        else:
            self.set_animation("idle")

        self.facing_right = player.movement.facing_right

        self.update(dt)

    # --------------------------------------------------
    # GET CURRENT FRAME
    # --------------------------------------------------

    def get_current_frame(self):

        animation = self.animations.get(
            self.current_animation
        )

        if animation is None:
            return None

        frames = animation["frames"]

        if not frames:
            return None

        index = min(
            self.current_frame,
            len(frames) - 1,
        )

        return frames[index]

    # --------------------------------------------------
    # FRAME SCALING
    # --------------------------------------------------

    def get_scaled_frame(self, size):

        frame = self.get_current_frame()

        if frame is None:
            return None

        size = tuple(map(int, size))

        if size[0] <= 0 or size[1] <= 0:
            return None

        cache_key = (
            self.current_animation,
            self.current_frame,
            size,
            self.facing_right,
        )

        if cache_key in self.sprite_cache:
            return self.sprite_cache[cache_key]

        scaled = pygame.transform.scale(
            frame,
            size,
        )

        if not self.facing_right:
            scaled = pygame.transform.flip(
                scaled,
                True,
                False,
            )

        self.sprite_cache[cache_key] = scaled

        return scaled

    # --------------------------------------------------
    # DRAW
    # --------------------------------------------------

    def draw(self, screen, rect):

        frame = self.get_scaled_frame(rect.size)

        if frame is None:
            return False

        screen.blit(frame, rect)

        return True

    # --------------------------------------------------
    # RESET
    # --------------------------------------------------

    def reset(self):

        self.current_animation = "idle"
        self.current_frame = 0

        self.animation_timer = 0.0
        self.animation_speed = self.ANIMATION_SPEEDS["idle"]

        self.finished = False
        self.facing_right = True

    # --------------------------------------------------
    # STATUS
    # --------------------------------------------------

    def is_finished(self):
        return self.finished

    def get_animation_name(self):
        return self.current_animation

    def clear_cache(self):
        self.sprite_cache.clear()
