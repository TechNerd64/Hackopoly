# This handles all... the board stuff.
import pygame
import resvg_py as resvg
import io
import assets.code.controls as controls
import assets.code.vars as vars


class Board:
    def __init__(
        self,
        corner_width=150,
        corner_height=150,
        tile_width=102,
        tile_height=150,
        tiles_per_side=7,
        render_scale=3,
        x_offset=0,
        y_offset=0
    ):
        self.corner_width = corner_width
        self.corner_height = corner_height
        self.tile_width = tile_width
        self.tile_height = tile_height
        self.tiles_per_side = tiles_per_side
        self.render_scale = render_scale

        controls.x_offset = x_offset
        controls.y_offset = y_offset

        self.board_size = (
            2 * self.corner_width +
            self.tiles_per_side * self.tile_width
        )

        # Board Tile Paths and Values
        self.tile_paths = {
            "1": {"path": "scratch-tile", "value": 50},
            "2": {"path": "personal-website", "value": 50},
            "3": {"path": "python", "value": 100},
            "4": {"path": "rust", "value": 100},
            "5": {"path": "java", "value": 100},
            "6": {"path": "pi", "value": 200},
            "7": {"path": "arduino", "value": 200},
            "8": {"path": "esp", "value": 300},
            "9": {"path": "linux", "value": 500},
            "10": {"path": "windows", "value": 500},
            "11": {"path": "evo", "value": 500},
            "12": {"path": "godot", "value": 750},
            "13": {"path": "pygame", "value": 750},
            "14": {"path": "turbowarp", "value": 750},
            "15": {"path": "git", "value": 1000},
            "16": {"path": "github", "value": 1000},
            "17": {"path": "vscode", "value": 1000},
            "18": {"path": "cpu", "value": 1000},
            "19": {"path": "gpu", "value": 1000},
            "20": {"path": "ram", "value": 2000},
            "21": {"path": "hq", "value": 3000},
            "22": {"path": "4", "value": 4},
            "chance": {"path": "chance", "value": 0}
        }

        self.board_layout = [
            "1", "2", "chance", "3", "4", "5", "6", "7", "8",
            "9", "10", "11", "chance", "12", "13", "14", "15", "16",
            "17", "18", "19", "20", "chance", "21", "22", "1", "2",
            "3", "4", "5", "chance", "6", "7", "8", "9", "10"
        ]

        self.board_surface = self.load_board()


    # Load corner SVG
    def prepare_corner(self, corner_name):
        svg_path = f"assets/corners/{corner_name}.svg"

        png_data = resvg.svg_to_bytes(
            svg_path=svg_path,
            width=self.corner_width * self.render_scale,
            height=self.corner_height * self.render_scale
        )

        image = pygame.image.load(
            io.BytesIO(png_data)
        ).convert_alpha()

        return pygame.transform.smoothscale(
            image,
            (self.corner_width, self.corner_height)
        )

    # Load tile SVG
    def prepare_tile(self, tile_name):
        svg_path = f"assets/tiles/{tile_name}.svg"

        png_data = resvg.svg_to_bytes(
            svg_path=svg_path,
            width=self.tile_width * self.render_scale,
            height=self.tile_height * self.render_scale
        )

        image = pygame.image.load(
            io.BytesIO(png_data)
        ).convert_alpha()

        return pygame.transform.smoothscale(
            image,
            (self.tile_width, self.tile_height)
        )

    # Build the board surface
    def load_board(self):
        board_surface = pygame.Surface(
            (self.board_size, self.board_size),
            pygame.SRCALPHA
        )

        corner_image = self.prepare_corner("GO")

        # Cache rendered SVGs
        tile_cache = {}

        for i, tile_id in enumerate(self.board_layout):
            tile_name = self.tile_paths[tile_id]["path"]

            if tile_name not in tile_cache:
                tile_cache[tile_name] = self.prepare_tile(tile_name)

            tile_image = tile_cache[tile_name]

            # Top row
            if i < self.tiles_per_side:
                x = self.corner_width + i * self.tile_width
                y = 0
                tile_image = pygame.transform.rotate(tile_image, 180)

            # Right column
            elif i < self.tiles_per_side * 2:
                x = self.board_size - self.tile_height
                y = self.corner_height + (i - self.tiles_per_side) * self.tile_width
                tile_image = pygame.transform.rotate(tile_image, 90)

            # Bottom row
            elif i < self.tiles_per_side * 3:
                x = self.corner_width + (
                    self.tiles_per_side - 1 -
                    (i - self.tiles_per_side * 2)
                ) * self.tile_width
                y = self.board_size - self.corner_height

            # Left column
            else:
                x = 0
                y = self.corner_height + (
                    self.tiles_per_side - 1 -
                    (i - self.tiles_per_side * 3)
                ) * self.tile_width
                tile_image = pygame.transform.rotate(tile_image, -90)

            board_surface.blit(tile_image, (x, y))

        # Corners
        board_surface.blit(corner_image, (0, 0))

        board_surface.blit(
            pygame.transform.rotate(corner_image, 270),
            (self.board_size - self.corner_width, 0)
        )

        board_surface.blit(
            pygame.transform.rotate(corner_image, 90),
            (0, self.board_size - self.corner_height)
        )

        board_surface.blit(
            pygame.transform.rotate(corner_image, 180),
            (
                self.board_size - self.corner_width,
                self.board_size - self.corner_height
            )
        )

        return board_surface

    # Display the board
    def draw(self, screen, rotation_angle=0):
        screen_width, screen_height = screen.get_size()
        padding = 40

        avaliable_w = max(1, screen_width - padding * 2)
        avaliable_h = max(1, screen_height - padding * 2)

        scale_factor = min(avaliable_w / self.board_size, avaliable_h / self.board_size)

        target_size = (
            max(1, int(self.board_size * scale_factor)),
            max(1, int(self.board_size * scale_factor))
        )

        if not hasattr(self, "last_size") or self.last_size != target_size:
                    self.scaled_board = pygame.transform.smoothscale(self.board_surface, target_size)
                    self.last_size = target_size
                    self.last_angle = None

        if not hasattr(self, "last_angle") or self.last_angle != rotation_angle:
            self.rotated_surface = pygame.transform.rotate(
                self.scaled_board,
                rotation_angle
            )

            self.last_angle = rotation_angle

        rotated_rect = self.rotated_surface.get_rect(
            center=(
                screen.get_width() // 2 + controls.x_offset,
                screen.get_height() // 2 + controls.y_offset
            )
        )

        screen.blit(self.rotated_surface, rotated_rect)
