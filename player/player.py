
import math
import pygame

from settings import (
    PLAYER_START_X,
    PLAYER_START_Y,
    PLAYER_WIDTH,
    PLAYER_HEIGHT,
    MAX_HEALTH
)

from player.movement import PlayerMovement


class Player:

    def __init__(self, game):

        self.game = game
        self.screen = game.screen

        self.width = max(54, PLAYER_WIDTH)
        self.height = max(100, PLAYER_HEIGHT)

        self.rect = pygame.Rect(
            PLAYER_START_X,
            PLAYER_START_Y,
            self.width,
            self.height
        )

        self.movement = PlayerMovement(self.rect)

        # Health
        self.max_health = MAX_HEALTH
        self.health = self.max_health

        self.invulnerable = False
        self.invulnerability_timer = 0.0
        self.damage_flash = 0.0

        self.invulnerability_duration = 1.0

        # Animation
        self.animation_time = 0.0
        self.animation_state = "idle"

        self.previous_on_ground = False
        self.landing_time = 0.0

        self.body_bob = 0.0
        self.leg_swing = 0.0
        self.arm_swing = 0.0

        self.facing_right = True
        self.interacting = False

        # Visual palette
        self.white = (238, 238, 238)
        self.graphite = (77, 72, 71)
        self.red = (223, 6, 6)
        self.crimson = (122, 8, 9)
        self.black = (22, 4, 4)
        self.metal = (115, 108, 105)

    # --------------------------------------------------
    # INPUT
    # --------------------------------------------------

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key in (
                pygame.K_SPACE,
                pygame.K_w,
                pygame.K_UP
            ):
                self.movement.jump()

            elif event.key == pygame.K_e:
                self.interacting = True

        elif event.type == pygame.KEYUP:

            if event.key in (
                pygame.K_SPACE,
                pygame.K_w,
                pygame.K_UP
            ):
                self.movement.release_jump()

            elif event.key == pygame.K_e:
                self.interacting = False

    # --------------------------------------------------
    # UPDATE
    # --------------------------------------------------

    def update(self, dt, platforms=None):

        dt = max(0.0, min(float(dt), 0.05))

        if platforms is None:
            platforms = []

        was_on_ground = self.movement.on_ground

        self.movement.update(dt, platforms)

        self.facing_right = self.movement.facing_right

        self.update_animation(dt, was_on_ground)
        self.update_damage_effects(dt)

    def update_animation(self, dt, was_on_ground):

        self.animation_time += dt

        moving = self.movement.is_moving()
        jumping = self.movement.is_jumping()
        falling = self.movement.is_falling()
        grounded = self.movement.on_ground

        if jumping:
            self.animation_state = "jump"

        elif falling:
            self.animation_state = "fall"

        elif grounded and not was_on_ground:
            self.animation_state = "land"
            self.landing_time = 0.16

        elif self.landing_time > 0:
            self.animation_state = "land"
            self.landing_time = max(0, self.landing_time - dt)

        elif moving:
            self.animation_state = "run"

        else:
            self.animation_state = "idle"

        if self.animation_state == "run":

            speed_ratio = min(
                1.0,
                abs(self.movement.velocity_x) / max(1, self.movement.speed)
            )

            self.leg_swing = math.sin(
                self.animation_time * 13
            ) * 0.65 * speed_ratio

            self.arm_swing = math.sin(
                self.animation_time * 13 + math.pi
            ) * 0.35 * speed_ratio

            self.body_bob = abs(
                math.sin(self.animation_time * 13)
            ) * 3 * speed_ratio

        elif self.animation_state == "idle":

            self.body_bob = math.sin(
                self.animation_time * 2.5
            ) * 1.5

            self.leg_swing = 0
            self.arm_swing = math.sin(
                self.animation_time * 2
            ) * 0.035

        elif self.animation_state == "jump":

            self.body_bob = -3
            self.leg_swing = -0.25
            self.arm_swing = -0.5

        elif self.animation_state == "fall":

            self.body_bob = 2
            self.leg_swing = 0.2
            self.arm_swing = 0.35

        elif self.animation_state == "land":

            self.body_bob = 5
            self.leg_swing = 0
            self.arm_swing = 0

    def update_damage_effects(self, dt):

        if self.invulnerability_timer > 0:

            self.invulnerability_timer = max(
                0,
                self.invulnerability_timer - dt
            )

            if self.invulnerability_timer <= 0:
                self.invulnerable = False

        if self.damage_flash > 0:
            self.damage_flash = max(
                0,
                self.damage_flash - dt
            )

    # --------------------------------------------------
    # DAMAGE
    # --------------------------------------------------

    def take_damage(self, amount=1):

        if self.invulnerable or self.health <= 0:
            return False

        self.health = max(0, self.health - amount)

        self.invulnerable = True
        self.invulnerability_timer = self.invulnerability_duration

        self.damage_flash = 0.25

        return True

    def heal(self, amount=1):

        self.health = min(
            self.max_health,
            self.health + amount
        )

    def is_alive(self):
        return self.health > 0

    # --------------------------------------------------
    # INTERACTION
    # --------------------------------------------------

    def get_interaction_rect(self):

        direction = 1 if self.facing_right else -1

        return pygame.Rect(
            self.rect.centerx + direction * 25 - 45,
            self.rect.centery - 35,
            90,
            70
        )

    def can_interact(self, target):

        target_rect = (
            target.rect
            if hasattr(target, "rect")
            else target
        )

        return self.get_interaction_rect().colliderect(target_rect)

    # --------------------------------------------------
    # ROBOT DRAWING
    # --------------------------------------------------

    def draw_robot(self, screen, rect):

        x = rect.x
        y = rect.y

        center = rect.centerx

        bob = int(self.body_bob)

        # Landing compression
        compression = 0

        if self.animation_state == "land":
            compression = 3

        body_y = y + 28 + bob + compression

        # Legs
        leg_length = 29

        left_leg_offset = int(
            math.sin(self.animation_time * 13) * 7
            if self.animation_state == "run"
            else self.leg_swing * 9
        )

        right_leg_offset = -left_leg_offset

        leg_positions = [
            (center - 11, body_y + 38, left_leg_offset),
            (center + 11, body_y + 38, right_leg_offset)
        ]

        for leg_x, leg_y, offset in leg_positions:

            pygame.draw.line(
                screen,
                self.black,
                (leg_x, leg_y),
                (leg_x + offset, leg_y + leg_length),
                12
            )

            pygame.draw.line(
                screen,
                self.graphite,
                (leg_x, leg_y),
                (leg_x + offset, leg_y + leg_length),
                8
            )

            boot = pygame.Rect(
                leg_x + offset - 8,
                leg_y + leg_length - 4,
                20,
                10
            )

            pygame.draw.rect(
                screen,
                self.black,
                boot,
                border_radius=3
            )

            pygame.draw.line(
                screen,
                self.red,
                (boot.x + 4, boot.bottom - 2),
                (boot.right - 3, boot.bottom - 2),
                2
            )

        # Arms
        arm_angle = self.arm_swing

        for side in (-1, 1):

            shoulder_x = center + side * 22
            shoulder_y = body_y + 8

            arm_end_x = shoulder_x + int(
                math.sin(arm_angle * side) * 12
            )

            arm_end_y = shoulder_y + 25

            pygame.draw.line(
                screen,
                self.black,
                (shoulder_x, shoulder_y),
                (arm_end_x, arm_end_y),
                13
            )

            pygame.draw.line(
                screen,
                self.graphite,
                (shoulder_x, shoulder_y),
                (arm_end_x, arm_end_y),
                9
            )

            pygame.draw.circle(
                screen,
                self.metal,
                (arm_end_x, arm_end_y),
                6
            )

        # Torso
        torso = pygame.Rect(
            center - 21,
            body_y,
            42,
            43 - compression
        )

        pygame.draw.rect(
            screen,
            self.black,
            torso.inflate(4, 4),
            border_radius=7
        )

        pygame.draw.rect(
            screen,
            self.graphite,
            torso,
            border_radius=6
        )

        pygame.draw.rect(
            screen,
            self.metal,
            torso,
            2,
            border_radius=6
        )

        # Chest shield
        shield_points = [
            (center, body_y + 9),
            (center + 11, body_y + 13),
            (center + 9, body_y + 26),
            (center, body_y + 33),
            (center - 9, body_y + 26),
            (center - 11, body_y + 13)
        ]

        pygame.draw.polygon(
            screen,
            self.crimson,
            shield_points
        )

        pygame.draw.line(
            screen,
            self.white,
            (center - 5, body_y + 19),
            (center + 5, body_y + 19),
            2
        )

        # Shoulder armor
        for side in (-1, 1):

            shoulder = pygame.Rect(
                center + side * 18 - 8,
                body_y - 2,
                17,
                17
            )

            pygame.draw.rect(
                screen,
                self.graphite,
                shoulder,
                border_radius=5
            )

            pygame.draw.rect(
                screen,
                self.crimson,
                shoulder,
                2,
                border_radius=5
            )

        # Neck
        pygame.draw.rect(
            screen,
            self.black,
            (center - 8, body_y - 8, 16, 11)
        )

        # Helmet
        helmet = pygame.Rect(
            center - 21,
            y + bob,
            42,
            34
        )

        pygame.draw.rect(
            screen,
            self.black,
            helmet.inflate(4, 4),
            border_radius=9
        )

        pygame.draw.rect(
            screen,
            self.graphite,
            helmet,
            border_radius=8
        )

        pygame.draw.rect(
            screen,
            self.metal,
            helmet,
            2,
            border_radius=8
        )

        # Visor
        visor = pygame.Rect(
            center - 16,
            y + 10 + bob,
            32,
            11
        )

        pygame.draw.rect(
            screen,
            self.black,
            visor,
            border_radius=4
        )

        pygame.draw.line(
            screen,
            self.red,
            (visor.left + 4, visor.centery),
            (visor.right - 4, visor.centery),
            4
        )

        # Helmet side details
        for side in (-1, 1):

            pygame.draw.circle(
                screen,
                self.crimson,
                (center + side * 21, y + 17 + bob),
                4
            )

        # Damage flash
        if self.damage_flash > 0:

            pygame.draw.rect(
                screen,
                self.red,
                rect,
                2,
                border_radius=7
            )

    # --------------------------------------------------
    # FINAL DRAW
    # --------------------------------------------------

    def draw(self, screen, camera=None):

        if self.invulnerable:

            if int(self.invulnerability_timer * 12) % 2 == 0:
                return

        draw_rect = self.rect.copy()

        if camera is not None:
            draw_rect = camera.apply(draw_rect)

        self.draw_robot(screen, draw_rect)
