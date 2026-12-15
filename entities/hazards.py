
import math
import pygame


WHITE = (238, 238, 238)
GRAPHITE = (77, 72, 71)
RED = (223, 6, 6)
CRIMSON = (122, 8, 9)
BLACK = (22, 4, 4)


class Hazard:

    TYPES = ("laser", "electric", "spikes")

    def __init__(self, x, y, width, height, hazard_type="laser",
                 damage=1, active=True):

        if hazard_type not in self.TYPES:
            raise ValueError(f"Unknown hazard type: {hazard_type}")

        self.rect = pygame.Rect(x, y, width, height)
        self.hazard_type = hazard_type

        self.damage = max(1, int(damage))
        self.active = active

        self.elapsed_time = 0.0
        self.animation_speed = 4.0

        self.cooldown = 0.8
        self.last_hit_time = -self.cooldown

        self.pulse = 0.0

    def update(self, dt):

        dt = max(0.0, min(float(dt), 0.05))
        self.elapsed_time += dt

        self.pulse = (
            0.5 + 0.5 * math.sin(
                self.elapsed_time * self.animation_speed
            )
        )

    def check_collision(self, player):

        if not self.active:
            return False

        player_rect = player.rect if hasattr(player, "rect") else player

        if not self.rect.colliderect(player_rect):
            return False

        if self.elapsed_time - self.last_hit_time < self.cooldown:
            return False

        self.last_hit_time = self.elapsed_time
        return True

    def damage_player(self, player):

        if not self.check_collision(player):
            return False

        if hasattr(player, "take_damage"):
            player.take_damage(self.damage)

        return True

    def draw(self, screen, camera=None):

        if not self.active:
            return

        draw_rect = self.rect.copy()

        if camera is not None:
            draw_rect = camera.apply(draw_rect)

        if self.hazard_type == "laser":
            self.draw_laser(screen, draw_rect)

        elif self.hazard_type == "electric":
            self.draw_electric(screen, draw_rect)

        elif self.hazard_type == "spikes":
            self.draw_spikes(screen, draw_rect)

    def draw_laser(self, screen, rect):

        glow = int(35 + self.pulse * 55)

        pygame.draw.rect(
            screen,
            (glow, 0, 0),
            rect.inflate(12, 12),
            border_radius=4
        )

        pygame.draw.rect(
            screen,
            CRIMSON,
            rect
        )

        pygame.draw.line(
            screen,
            (255, 75, 75),
            rect.midleft,
            rect.midright,
            3
        )

        pygame.draw.circle(
            screen,
            RED,
            rect.midleft,
            7
        )

        pygame.draw.circle(
            screen,
            RED,
            rect.midright,
            7
        )

    def draw_electric(self, screen, rect):

        pygame.draw.rect(
            screen,
            GRAPHITE,
            rect
        )

        pygame.draw.rect(
            screen,
            CRIMSON,
            rect,
            2
        )

        # Animated electric arcs
        for index in range(4):

            x = rect.left + (index + 0.5) * rect.width / 4

            offset = math.sin(
                self.elapsed_time * 12 + index
            ) * 5

            points = [
                (int(x), rect.top),
                (int(x + offset), rect.top - 12),
                (int(x - offset), rect.top - 22),
                (int(x), rect.top - 32)
            ]

            pygame.draw.lines(
                screen,
                RED,
                False,
                points,
                3
            )

    def draw_spikes(self, screen, rect):

        pygame.draw.rect(
            screen,
            GRAPHITE,
            rect
        )

        spike_count = max(1, rect.width // 25)
        spike_width = rect.width / spike_count

        for index in range(spike_count):

            left = int(rect.left + index * spike_width)
            right = int(left + spike_width)
            center = (left + right) // 2

            points = [
                (left, rect.bottom),
                (center, rect.top),
                (right, rect.bottom)
            ]

            pygame.draw.polygon(
                screen,
                CRIMSON,
                points
            )

            pygame.draw.polygon(
                screen,
                RED,
                points,
                2
            )

    def enable(self):
        self.active = True

    def disable(self):
        self.active = False

    def reset(self):
        self.elapsed_time = 0.0
        self.last_hit_time = -self.cooldown
