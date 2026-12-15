
import math
import pygame

from core.base_scene import BaseScene
from core.camera import Camera
from player.player import Player
from ui.theme import draw_text, get_font


# CYBERGUARD visual identity
WHITE = (238, 238, 238)
GRAPHITE = (77, 72, 71)
RED = (223, 6, 6)
CRIMSON = (122, 8, 9)
BLACK = (22, 4, 4)
MUTED = (175, 168, 166)

WORLD_WIDTH = 3600
GROUND_Y = 650


class Level1Scene(BaseScene):

    def __init__(self, game):
        super().__init__(game)

        self.elapsed_time = 0.0
        self.world_width = WORLD_WIDTH
        self.world_height = 768

        self.player = Player(game)

        self.platforms = [
            pygame.Rect(0, GROUND_Y, WORLD_WIDTH, 150),

            pygame.Rect(470, 540, 220, 28),
            pygame.Rect(850, 465, 230, 28),
            pygame.Rect(1260, 535, 250, 28),
            pygame.Rect(1740, 455, 230, 28),
            pygame.Rect(2180, 520, 250, 28),
            pygame.Rect(2630, 445, 240, 28),
            pygame.Rect(3100, 530, 250, 28),
        ]

        self.camera = Camera(
            self.screen.get_width(),
            self.screen.get_height(),
            self.world_width,
            self.world_height
        )

        self.player.movement.reset(120, GROUND_Y - self.player.rect.height)

        self.terminal = pygame.Rect(3310, GROUND_Y - 125, 75, 125)

        self.terminal_open = False
        self.answer = ""
        self.message = "APPROACH THE TERMINAL AND PRESS E"
        self.message_timer = 0.0
        self.level_completed = False

        self.font_small = get_font(17)
        self.font_medium = get_font(22, bold=True)
        self.font_large = get_font(30, bold=True)

    def on_enter(self):
        self.active = True

    def on_exit(self):
        self.active = False

    def show_message(self, message, duration=3.0):
        self.message = message
        self.message_timer = duration

    def near_terminal(self):
        interaction_area = self.terminal.inflate(150, 100)
        return self.player.rect.colliderect(interaction_area)

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                if self.terminal_open:
                    self.close_terminal()
                else:
                    from scenes.pause_menu import PauseMenuScene
                    # Pause menu will be connected when that scene is implemented.
                    self.show_message("PAUSE MENU IS NOT AVAILABLE YET")
                return

            if self.terminal_open:
                if event.key == pygame.K_BACKSPACE:
                    self.answer = self.answer[:-1]

                elif event.key == pygame.K_RETURN:
                    self.check_answer()

                elif event.unicode and event.unicode.isprintable():
                    if len(self.answer) < 30:
                        self.answer += event.unicode.upper()

                return

            if event.key == pygame.K_e:
                if self.near_terminal() and not self.level_completed:
                    self.open_terminal()

        self.player.handle_event(event)

    def open_terminal(self):
        self.terminal_open = True
        self.answer = ""
        self.player.movement.disable()

    def close_terminal(self):
        self.terminal_open = False
        self.answer = ""
        self.player.movement.enable()

    def check_answer(self):

        if self.answer.strip().upper() == "ACCESS GRANTED":
            self.level_completed = True
            self.close_terminal()
            self.show_message("ENCRYPTION SOLVED - DATA GATE UNLOCKED!", 6.0)
        else:
            self.answer = ""
            self.show_message("INCORRECT DECRYPTION. TRY AGAIN.", 3.0)

    def update(self, dt):

        dt = max(0.0, min(float(dt), 0.05))
        self.elapsed_time += dt

        if self.message_timer > 0:
            self.message_timer -= dt

        if not self.terminal_open:
            self.player.update(dt, self.platforms)

        self.camera.follow(self.player, dt)

    # --------------------------------------------------
    # WORLD DRAWING
    # --------------------------------------------------

    def draw_background(self, screen):

        width, height = screen.get_size()

        screen.fill(BLACK)

        # Distant industrial structures
        for index in range(12):
            x = index * 360 - int(self.camera.offset_x * 0.25)

            building = pygame.Rect(x, 155, 230, 490)

            pygame.draw.rect(
                screen,
                (35, 31, 30),
                building
            )

            pygame.draw.rect(
                screen,
                (60, 53, 51),
                building,
                2
            )

            for row in range(5):
                window = pygame.Rect(
                    x + 25,
                    195 + row * 75,
                    65,
                    32
                )

                pygame.draw.rect(
                    screen,
                    (65, 17, 17),
                    window,
                    border_radius=3
                )

        # Ceiling beams
        for x in range(-100, width + 200, 180):
            pygame.draw.line(
                screen,
                (58, 52, 50),
                (x, 0),
                (x + 90, 105),
                5
            )

        # Emergency lights
        pulse = 0.65 + 0.35 * math.sin(self.elapsed_time * 3)

        for x in range(90, width, 350):
            pygame.draw.circle(
                screen,
                (int(110 * pulse), 5, 5),
                (x, 95),
                7
            )

    def draw_platforms(self, screen):

        for platform in self.platforms:

            rect = self.camera.apply(platform)

            pygame.draw.rect(
                screen,
                GRAPHITE,
                rect
            )

            pygame.draw.rect(
                screen,
                (105, 95, 91),
                (rect.x, rect.y, rect.width, 7)
            )

            pygame.draw.line(
                screen,
                CRIMSON,
                (rect.left, rect.bottom - 4),
                (rect.right, rect.bottom - 4),
                3
            )

            # Floor warning markings
            if platform.width > 500:
                for x in range(rect.left, rect.right, 100):
                    pygame.draw.line(
                        screen,
                        (100, 12, 12),
                        (x, rect.top + 15),
                        (x + 35, rect.top + 15),
                        3
                    )

    def draw_terminal(self, screen):

        rect = self.camera.apply(self.terminal)

        pygame.draw.rect(
            screen,
            (45, 40, 39),
            rect,
            border_radius=5
        )

        pygame.draw.rect(
            screen,
            CRIMSON,
            rect,
            3,
            border_radius=5
        )

        display = pygame.Rect(
            rect.x + 10,
            rect.y + 12,
            rect.width - 20,
            48
        )

        pygame.draw.rect(
            screen,
            BLACK,
            display,
            border_radius=3
        )

        light_color = RED if not self.level_completed else (170, 35, 35)

        pygame.draw.circle(
            screen,
            light_color,
            (rect.centerx, rect.bottom - 20),
            7
        )

        pygame.draw.line(
            screen,
            (125, 112, 107),
            (rect.x + 12, rect.y + 75),
            (rect.right - 12, rect.y + 75),
            2
        )

        if self.near_terminal() and not self.terminal_open and not self.level_completed:
            self.draw_world_text(
                screen,
                "PRESS E TO INTERACT",
                (rect.centerx, rect.top - 25),
                RED
            )

    def draw_world_text(self, screen, text, position, color=WHITE):

        font = self.font_small
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=position)
        screen.blit(surface, rect)

    # --------------------------------------------------
    # HUD
    # --------------------------------------------------

    def draw_hud(self, screen):

        width, height = screen.get_size()

        hud = pygame.Rect(22, 18, 360, 82)

        pygame.draw.rect(
            screen,
            (28, 24, 23),
            hud,
            border_radius=8
        )

        pygame.draw.rect(
            screen,
            CRIMSON,
            hud,
            2,
            border_radius=8
        )

        draw_text(
            screen,
            "CYBERGUARD  /  LEVEL 01",
            17,
            WHITE,
            (hud.x + 18, hud.y + 13),
            center=False,
            bold=True
        )

        draw_text(
            screen,
            "ENCRYPTED DISTRICT",
            15,
            RED,
            (hud.x + 18, hud.y + 42),
            center=False,
            bold=True
        )

        draw_text(
            screen,
            "MOVE: A/D OR ARROWS     JUMP: SPACE",
            15,
            MUTED,
            (width - 25, 28),
            center=False
        )

        draw_text(
            screen,
            "INTERACT: E",
            15,
            MUTED,
            (width - 25, 52),
            center=False
        )

        if self.message_timer > 0:

            message_rect = pygame.Rect(
                width // 2 - 330,
                height - 75,
                660,
                45
            )

            pygame.draw.rect(
                screen,
                (32, 25, 24),
                message_rect,
                border_radius=6
            )

            pygame.draw.rect(
                screen,
                CRIMSON,
                message_rect,
                1,
                border_radius=6
            )

            draw_text(
                screen,
                self.message,
                17,
                WHITE,
                message_rect.center,
                bold=True
            )

    # --------------------------------------------------
    # IN-WORLD CIPHER TERMINAL
    # --------------------------------------------------

    def draw_terminal_interface(self, screen):

        width, height = screen.get_size()

        overlay = pygame.Surface(
            (width, height),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 190))
        screen.blit(overlay, (0, 0))

        panel = pygame.Rect(
            width // 2 - 340,
            height // 2 - 190,
            680,
            380
        )

        pygame.draw.rect(
            screen,
            (31, 26, 25),
            panel,
            border_radius=10
        )

        pygame.draw.rect(
            screen,
            RED,
            panel,
            2,
            border_radius=10
        )

        draw_text(
            screen,
            "CYBERNET SECURITY TERMINAL",
            25,
            WHITE,
            (panel.centerx, panel.y + 42),
            bold=True
        )

        draw_text(
            screen,
            "LEVEL 01  /  CAESAR CIPHER",
            17,
            RED,
            (panel.centerx, panel.y + 83),
            bold=True
        )

        draw_text(
            screen,
            "The data gate is locked. Decrypt the message:",
            18,
            MUTED,
            (panel.centerx, panel.y + 137)
        )

        draw_text(
            screen,
            "DFFHVV JUDQWHG",
            34,
            WHITE,
            (panel.centerx, panel.y + 190),
            bold=True
        )

        input_box = pygame.Rect(
            panel.x + 90,
            panel.y + 235,
            panel.width - 180,
            48
        )

        pygame.draw.rect(
            screen,
            BLACK,
            input_box,
            border_radius=5
        )

        pygame.draw.rect(
            screen,
            CRIMSON,
            input_box,
            2,
            border_radius=5
        )

        displayed_answer = self.answer if self.answer else "TYPE DECRYPTED MESSAGE"

        draw_text(
            screen,
            displayed_answer,
            19,
            WHITE if self.answer else MUTED,
            input_box.center
        )

        draw_text(
            screen,
            "ENTER: SUBMIT     BACKSPACE: DELETE     ESC: CLOSE",
            14,
            MUTED,
            (panel.centerx, panel.bottom - 25)
        )

    # --------------------------------------------------
    # MAIN DRAW
    # --------------------------------------------------

    def draw(self, screen):

        self.screen = screen

        self.draw_background(screen)
        self.draw_platforms(screen)
        self.draw_terminal(screen)

        self.player.draw(screen, self.camera)

        self.draw_hud(screen)

        if self.terminal_open:
            self.draw_terminal_interface(screen)

        if self.level_completed:
            width, height = screen.get_size()

            draw_text(
                screen,
                "DATA GATE UNLOCKED",
                30,
                RED,
                (width // 2, height // 2),
                bold=True
            )
