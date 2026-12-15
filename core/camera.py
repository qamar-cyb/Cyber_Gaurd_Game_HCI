
# core/camera.py

import pygame


class Camera:
    """
    Side-scrolling camera for CYBERGUARD.

    Follows the player smoothly while keeping the
    camera inside the level boundaries.
    """

    def __init__(
        self,
        width,
        height,
        world_width,
        world_height,
        follow_speed=7.0,
    ):

        self.width = width
        self.height = height

        self.world_width = world_width
        self.world_height = world_height

        self.follow_speed = follow_speed

        self.offset_x = 0.0
        self.offset_y = 0.0

        self.target_x = 0.0
        self.target_y = 0.0

        self.dead_zone_x = 0.35
        self.dead_zone_y = 0.20

        self.bounds = pygame.Rect(
            0,
            0,
            world_width,
            world_height,
        )

    # --------------------------------------------------
    # CAMERA TARGET
    # --------------------------------------------------

    def follow(self, target, dt=0.016):

        if hasattr(target, "rect"):
            target_rect = target.rect
        else:
            target_rect = target

        if not isinstance(target_rect, pygame.Rect):
            raise TypeError(
                "Camera target must be a pygame.Rect "
                "or an object containing a rect."
            )

        # Keep player near the center of the screen.
        desired_x = (
            target_rect.centerx
            - self.width * self.dead_zone_x
        )

        desired_y = (
            target_rect.centery
            - self.height * self.dead_zone_y
        )

        self.target_x = desired_x
        self.target_y = desired_y

        dt = max(0.0, min(float(dt), 0.05))

        smoothing = 1.0 - pow(
            0.001,
            self.follow_speed * dt,
        )

        self.offset_x += (
            self.target_x - self.offset_x
        ) * smoothing

        self.offset_y += (
            self.target_y - self.offset_y
        ) * smoothing

        self.clamp()

    # --------------------------------------------------
    # CAMERA BOUNDARIES
    # --------------------------------------------------

    def clamp(self):

        max_x = max(
            0,
            self.world_width - self.width,
        )

        max_y = max(
            0,
            self.world_height - self.height,
        )

        self.offset_x = max(
            0,
            min(self.offset_x, max_x),
        )

        self.offset_y = max(
            0,
            min(self.offset_y, max_y),
        )

    # --------------------------------------------------
    # WORLD TO SCREEN
    # --------------------------------------------------

    def apply(self, target):

        if isinstance(target, pygame.Rect):

            return pygame.Rect(
                round(target.x - self.offset_x),
                round(target.y - self.offset_y),
                target.width,
                target.height,
            )

        if isinstance(target, pygame.Vector2):

            return pygame.Vector2(
                target.x - self.offset_x,
                target.y - self.offset_y,
            )

        if isinstance(target, (tuple, list)):

            return (
                round(target[0] - self.offset_x),
                round(target[1] - self.offset_y),
            )

        raise TypeError(
            "Unsupported camera target type."
        )

    # --------------------------------------------------
    # SCREEN TO WORLD
    # --------------------------------------------------

    def reverse_apply(self, target):

        if isinstance(target, pygame.Rect):

            return pygame.Rect(
                round(target.x + self.offset_x),
                round(target.y + self.offset_y),
                target.width,
                target.height,
            )

        if isinstance(target, (tuple, list)):

            return (
                round(target[0] + self.offset_x),
                round(target[1] + self.offset_y),
            )

        raise TypeError(
            "Unsupported camera target type."
        )

    # --------------------------------------------------
    # WORLD SETTINGS
    # --------------------------------------------------

    def set_world_size(self, width, height):

        self.world_width = width
        self.world_height = height

        self.bounds = pygame.Rect(
            0,
            0,
            width,
            height,
        )

        self.clamp()

    def resize(self, width, height):

        self.width = width
        self.height = height

        self.clamp()

    # --------------------------------------------------
    # RESET
    # --------------------------------------------------

    def reset(self, x=0, y=0):

        self.offset_x = float(x)
        self.offset_y = float(y)

        self.target_x = float(x)
        self.target_y = float(y)

        self.clamp()

    # --------------------------------------------------
    # CAMERA POSITION
    # --------------------------------------------------

    def get_offset(self):

        return pygame.Vector2(
            self.offset_x,
            self.offset_y,
        )

    def get_view_rect(self):

        return pygame.Rect(
            round(self.offset_x),
            round(self.offset_y),
            self.width,
            self.height,
        )
