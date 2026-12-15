
import pygame

from settings import PLAYER_SPEED, PLAYER_JUMP_SPEED, GRAVITY


class PlayerMovement:

    def __init__(
        self,
        rect,
        speed=PLAYER_SPEED,
        jump_speed=PLAYER_JUMP_SPEED,
        gravity=GRAVITY
    ):
        self.rect = rect

        self.speed = float(speed)
        self.jump_speed = float(jump_speed)
        self.gravity = float(gravity)

        self.position_x = float(rect.x)
        self.position_y = float(rect.y)

        self.velocity_x = 0.0
        self.velocity_y = 0.0

        self.on_ground = False
        self.enabled = True
        self.facing_right = True

        # Responsive movement
        self.ground_acceleration = 2400.0
        self.air_acceleration = 1500.0
        self.ground_friction = 2800.0

        # Jump controls
        self.max_fall_speed = 1100.0
        self.coyote_duration = 0.12
        self.coyote_timer = 0.0

        self.jump_buffer_duration = 0.12
        self.jump_buffer_timer = 0.0

        # Variable jump height
        self.jump_cut_multiplier = 0.45

    def approach(self, current, target, amount):
        if current < target:
            return min(current + amount, target)

        return max(current - amount, target)

    def handle_horizontal_input(self, keys, dt):

        if not self.enabled:
            self.velocity_x = 0.0
            return

        moving_left = keys[pygame.K_a] or keys[pygame.K_LEFT]
        moving_right = keys[pygame.K_d] or keys[pygame.K_RIGHT]

        direction = 0

        if moving_left and not moving_right:
            direction = -1
            self.facing_right = False

        elif moving_right and not moving_left:
            direction = 1
            self.facing_right = True

        if direction != 0:

            acceleration = (
                self.ground_acceleration
                if self.on_ground
                else self.air_acceleration
            )

            self.velocity_x = self.approach(
                self.velocity_x,
                direction * self.speed,
                acceleration * dt
            )

        else:

            if self.on_ground:
                self.velocity_x = self.approach(
                    self.velocity_x,
                    0.0,
                    self.ground_friction * dt
                )
            else:
                self.velocity_x = self.approach(
                    self.velocity_x,
                    0.0,
                    self.air_acceleration * 0.35 * dt
                )

    def jump(self):

        if not self.enabled:
            return False

        self.jump_buffer_timer = self.jump_buffer_duration

        if self.on_ground or self.coyote_timer > 0:
            self.perform_jump()
            return True

        return False

    def perform_jump(self):

        self.velocity_y = -self.jump_speed
        self.on_ground = False
        self.coyote_timer = 0.0
        self.jump_buffer_timer = 0.0

    def release_jump(self):

        if self.velocity_y < 0:
            self.velocity_y *= self.jump_cut_multiplier

    def apply_gravity(self, dt):

        self.velocity_y += self.gravity * dt

        self.velocity_y = min(
            self.velocity_y,
            self.max_fall_speed
        )

    def move_horizontal(self, dt, platforms):

        self.position_x += self.velocity_x * dt
        self.rect.x = round(self.position_x)

        for platform in platforms:

            if not self.rect.colliderect(platform):
                continue

            if self.velocity_x > 0:
                self.rect.right = platform.left

            elif self.velocity_x < 0:
                self.rect.left = platform.right

            self.position_x = float(self.rect.x)
            self.velocity_x = 0.0

    def move_vertical(self, dt, platforms):

        previous_bottom = self.rect.bottom

        self.position_y += self.velocity_y * dt
        self.rect.y = round(self.position_y)

        self.on_ground = False

        for platform in platforms:

            if not self.rect.colliderect(platform):
                continue

            if self.velocity_y > 0:

                if previous_bottom <= platform.top + 5:
                    self.rect.bottom = platform.top
                    self.position_y = float(self.rect.y)

                    self.velocity_y = 0.0
                    self.on_ground = True

            elif self.velocity_y < 0:

                self.rect.top = platform.bottom
                self.position_y = float(self.rect.y)

                self.velocity_y = 0.0

        if self.on_ground:
            self.coyote_timer = self.coyote_duration

    def update(self, dt, platforms, keys=None):

        if not self.enabled:
            self.velocity_x = 0.0
            return

        dt = max(0.0, min(float(dt), 0.05))

        if keys is None:
            keys = pygame.key.get_pressed()

        self.handle_horizontal_input(keys, dt)

        if self.on_ground:
            self.coyote_timer = self.coyote_duration
        else:
            self.coyote_timer = max(
                0.0,
                self.coyote_timer - dt
            )

        if self.jump_buffer_timer > 0:
            self.jump_buffer_timer = max(
                0.0,
                self.jump_buffer_timer - dt
            )

        if self.jump_buffer_timer > 0 and (
            self.on_ground or self.coyote_timer > 0
        ):
            self.perform_jump()

        self.move_horizontal(dt, platforms)

        self.apply_gravity(dt)
        self.move_vertical(dt, platforms)

    def stop(self):
        self.velocity_x = 0.0

    def disable(self):
        self.enabled = False
        self.velocity_x = 0.0

    def enable(self):
        self.enabled = True

    def reset(self, x, y):

        self.position_x = float(x)
        self.position_y = float(y)

        self.rect.x = int(x)
        self.rect.y = int(y)

        self.velocity_x = 0.0
        self.velocity_y = 0.0

        self.on_ground = False
        self.coyote_timer = 0.0
        self.jump_buffer_timer = 0.0

    def is_moving(self):
        return abs(self.velocity_x) > 5

    def is_jumping(self):
        return self.velocity_y < 0 and not self.on_ground

    def is_falling(self):
        return self.velocity_y > 0 and not self.on_ground

    def get_direction(self):
        return "right" if self.facing_right else "left"
