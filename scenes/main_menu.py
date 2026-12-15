
# scenes/main_menu.py

import pygame

from core.base_scene import BaseScene


class MainMenuScene(BaseScene):

    def __init__(self, game):
        super().__init__(game)

        self.elapsed_time = 0.0

        self.colors = {
            "white": (238, 238, 238),
            "graphite": (77, 72, 71),
            "red": (223, 6, 6),
            "crimson": (122, 8, 9),
            "black": (22, 4, 4),
            "muted": (160, 151, 149),
            "panel": (31, 24, 24),
        }

        self.background = None
        self.logo = None
        self.buttons = []

        self.menu_panel = pygame.Rect(0, 0, 0, 0)
        self.screen_size = (0, 0)

        self.load_assets()
        self.create_buttons()
        self.layout_buttons()

    # --------------------------------------------------
    # ASSETS
    # --------------------------------------------------

    def load_assets(self):
        self.background = self.game.asset_manager.load_background(
            "bg.webp"
        )

        self.logo = self.game.asset_manager.load_icon(
            "logo.webp"
        )

    # --------------------------------------------------
    # BUTTONS
    # --------------------------------------------------

    def create_buttons(self):
        self.buttons = [
            {
                "text": "NEW GAME",
                "action": self.start_game,
                "enabled": True,
            },
            {
                "text": "CONTINUE",
                "action": None,
                "enabled": False,
            },
            {
                "text": "HOW TO PLAY",
                "action": self.open_how_to_play,
                "enabled": True,
            },
            {
                "text": "SETTINGS",
                "action": self.open_settings,
                "enabled": True,
            },
            {
                "text": "EXIT GAME",
                "action": self.quit_game,
                "enabled": True,
            },
        ]

    def layout_buttons(self):
        width, height = self.screen.get_size()

        panel_width = min(430, int(width * 0.38))
        panel_width = max(250, min(panel_width, width - 30))

        panel_height = min(470, height - 30)
        panel_height = max(180, panel_height)

        panel_x = int(width * 0.70 - panel_width / 2)
        panel_x = max(15, min(panel_x, width - panel_width - 15))

        panel_y = max(15, (height - panel_height) // 2)

        self.menu_panel = pygame.Rect(
            panel_x,
            panel_y,
            panel_width,
            panel_height,
        )

        # Responsive button sizing
        button_width = panel_width - 50
        button_height = min(52, max(30, int(height * 0.068)))
        gap = min(13, max(5, int(height * 0.017)))

        total_height = (
            len(self.buttons) * button_height
            + (len(self.buttons) - 1) * gap
        )

        available_height = max(0, panel_height - 105)
        start_y = panel_y + 90

        if total_height > available_height:
            button_height = max(
                24,
                (available_height - (len(self.buttons) - 1) * 4)
                // len(self.buttons),
            )
            gap = 4

        total_height = (
            len(self.buttons) * button_height
            + (len(self.buttons) - 1) * gap
        )

        start_y = self.menu_panel.centery - total_height // 2 + 20

        for index, button in enumerate(self.buttons):
            button["rect"] = pygame.Rect(
                panel_x + (panel_width - button_width) // 2,
                start_y + index * (button_height + gap),
                button_width,
                button_height,
            )

        self.screen_size = (width, height)

    # --------------------------------------------------
    # NAVIGATION
    # --------------------------------------------------

    def start_game(self):
        from scenes.tutorial import TutorialScene
        self.game.change_scene(TutorialScene)

    def open_how_to_play(self):
        from scenes.how_to_play import HowToPlayScene
        self.game.change_scene(HowToPlayScene)

    def open_settings(self):
        from scenes.settings_scene import SettingsScene
        self.game.change_scene(SettingsScene)

    def quit_game(self):
        self.game.running = False

    # --------------------------------------------------
    # EVENTS
    # --------------------------------------------------

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                self.quit_game()

            elif event.key == pygame.K_F11:
                self.game.toggle_fullscreen()

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                for button in self.buttons:

                    if (
                        button["enabled"]
                        and button["rect"].collidepoint(event.pos)
                    ):
                        if button["action"]:
                            button["action"]()

                        return

    # --------------------------------------------------
    # UPDATE
    # --------------------------------------------------

    def update(self, dt):
        self.elapsed_time += dt

        if self.screen.get_size() != self.screen_size:
            self.layout_buttons()

    # --------------------------------------------------
    # FONT AND TEXT
    # --------------------------------------------------

    def get_font(self, size, bold=False):
        font_type = "heading" if bold else "body"

        return self.game.asset_manager.get_font(
            font_type,
            max(10, int(size)),
        )

    def draw_text(
        self,
        screen,
        text,
        size,
        color,
        position,
        center=False,
        bold=False,
    ):
        font = self.get_font(size, bold)

        surface = font.render(
            str(text),
            True,
            color,
        )

        rect = surface.get_rect()

        if center:
            rect.center = position
        else:
            rect.topleft = position

        screen.blit(surface, rect)

        return rect

    # --------------------------------------------------
    # BACKGROUND
    # --------------------------------------------------

    def draw_background(self, screen):

        width, height = screen.get_size()

        if self.background is not None:

            background = pygame.transform.smoothscale(
                self.background,
                (width, height),
            )

            screen.blit(background, (0, 0))

        else:
            screen.fill(self.colors["black"])

        # Readability overlay
        overlay = pygame.Surface(
            (width, height),
            pygame.SRCALPHA,
        )

        overlay.fill((12, 3, 3, 105))

        screen.blit(overlay, (0, 0))

    # --------------------------------------------------
    # BRANDING
    # --------------------------------------------------

    def draw_branding(self, screen):

        width, height = screen.get_size()

        scale = min(
            width / 1366,
            height / 768,
        )

        left_x = max(20, int(width * 0.075))
        top_y = int(height * 0.15)

        self.draw_text(
            screen,
            "CYBERNET SECURITY INITIATIVE",
            15 * scale,
            self.colors["muted"],
            (left_x, top_y),
            bold=True,
        )

        # Logo
        logo_size = max(35, int(105 * scale))

        if self.logo is not None:

            logo = pygame.transform.smoothscale(
                self.logo,
                (logo_size, logo_size),
            )

            screen.blit(
                logo,
                (left_x, int(height * 0.27)),
            )

        title_y = int(height * 0.48)

        self.draw_text(
            screen,
            "CYBERGUARD",
            60 * scale,
            self.colors["white"],
            (left_x, title_y),
            bold=True,
        )

        line_y = title_y + int(65 * scale)

        pygame.draw.rect(
            screen,
            self.colors["red"],
            (
                left_x,
                line_y,
                max(45, int(95 * scale)),
                max(2, int(4 * scale)),
            ),
        )

        self.draw_text(
            screen,
            "ESCAPE THE DIGITAL WORLD",
            20 * scale,
            self.colors["red"],
            (left_x, title_y + int(85 * scale)),
            bold=True,
        )

        description = [
            "A compromised digital world.",
            "Five security challenges.",
            "One mission: survive and escape.",
        ]

        for index, line in enumerate(description):

            self.draw_text(
                screen,
                line,
                19 * scale,
                self.colors["muted"],
                (
                    left_x,
                    title_y + int((130 + index * 29) * scale),
                ),
            )

    # --------------------------------------------------
    # MENU PANEL
    # --------------------------------------------------

    def draw_menu_panel(self, screen):

        panel = self.menu_panel

        panel_surface = pygame.Surface(
            (panel.width, panel.height),
            pygame.SRCALPHA,
        )

        pygame.draw.rect(
            panel_surface,
            (22, 4, 4, 235),
            panel_surface.get_rect(),
            border_radius=8,
        )

        pygame.draw.rect(
            panel_surface,
            (*self.colors["crimson"], 220),
            panel_surface.get_rect(),
            width=2,
            border_radius=8,
        )

        screen.blit(
            panel_surface,
            panel.topleft,
        )

        scale = min(
            screen.get_width() / 1366,
            screen.get_height() / 768,
        )

        self.draw_text(
            screen,
            "MAIN MENU",
            27 * scale,
            self.colors["white"],
            (panel.centerx, panel.y + int(43 * scale)),
            center=True,
            bold=True,
        )

        self.draw_text(
            screen,
            "SELECT YOUR NEXT OPERATION",
            13 * scale,
            self.colors["muted"],
            (panel.centerx, panel.y + int(76 * scale)),
            center=True,
        )

        pygame.draw.line(
            screen,
            self.colors["crimson"],
            (
                panel.x + 20,
                panel.y + int(96 * scale),
            ),
            (
                panel.right - 20,
                panel.y + int(96 * scale),
            ),
            1,
        )

        mouse_position = pygame.mouse.get_pos()

        for button in self.buttons:

            rect = button["rect"]

            enabled = button["enabled"]

            hovered = (
                enabled
                and rect.collidepoint(mouse_position)
            )

            if not enabled:

                bg = (35, 29, 29)
                border = self.colors["graphite"]
                text_color = self.colors["muted"]

            elif hovered:

                bg = self.colors["crimson"]
                border = self.colors["red"]
                text_color = self.colors["white"]

            else:

                bg = (40, 30, 30)
                border = self.colors["graphite"]
                text_color = self.colors["white"]

            pygame.draw.rect(
                screen,
                bg,
                rect,
                border_radius=5,
            )

            pygame.draw.rect(
                screen,
                border,
                rect,
                width=1,
                border_radius=5,
            )

            if enabled:

                pygame.draw.rect(
                    screen,
                    (
                        self.colors["red"]
                        if hovered
                        else self.colors["crimson"]
                    ),
                    (
                        rect.x,
                        rect.y + max(4, rect.height // 6),
                        4,
                        max(10, rect.height * 2 // 3),
                    ),
                    border_radius=2,
                )

            self.draw_text(
                screen,
                button["text"],
                min(19 * scale, rect.height * 0.42),
                text_color,
                rect.center,
                center=True,
                bold=True,
            )

        self.draw_text(
            screen,
            "VERSION 1.0.0",
            12 * scale,
            self.colors["muted"],
            (
                panel.centerx,
                panel.bottom - max(15, int(20 * scale)),
            ),
            center=True,
        )

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    def draw_footer(self, screen):

        width, height = screen.get_size()

        scale = min(
            width / 1366,
            height / 768,
        )

        footer_y = height - max(25, int(29 * scale))

        pygame.draw.line(
            screen,
            self.colors["crimson"],
            (20, height - max(35, int(42 * scale))),
            (width - 20, height - max(35, int(42 * scale))),
            1,
        )

        left_text = "CYBERGUARD PROJECT"
        right_text = "YOUR KNOWLEDGE IS YOUR WEAPON"

        left_font = self.get_font(12 * scale)
        right_font = self.get_font(12 * scale, bold=True)

        left_surface = left_font.render(
            left_text,
            True,
            self.colors["muted"],
        )

        right_surface = right_font.render(
            right_text,
            True,
            self.colors["red"],
        )

        left_rect = left_surface.get_rect(
            midleft=(25, footer_y)
        )

        right_rect = right_surface.get_rect(
            midright=(width - 25, footer_y)
        )

        # Prevent overlap on narrow windows
        if left_rect.right + 15 > right_rect.left:

            right_surface = right_font.render(
                "CYBERGUARD",
                True,
                self.colors["red"],
            )

            right_rect = right_surface.get_rect(
                midright=(width - 25, footer_y)
            )

        screen.blit(left_surface, left_rect)
        screen.blit(right_surface, right_rect)

    # --------------------------------------------------
    # MAIN DRAW
    # --------------------------------------------------

    def draw(self, screen):

        self.screen = screen

        if screen.get_size() != self.screen_size:
            self.layout_buttons()

        self.draw_background(screen)
        self.draw_branding(screen)
        self.draw_menu_panel(screen)
        self.draw_footer(screen)
