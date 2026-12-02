import pygame
import resvg_py as resvg
import io

class Board:
    def __init__(
        self,
        corner_width=150,
        corner_height=150,
        tile_width=102,
        tile_height=150,
        tiles_per_side=9,
        render_scale=3,
        x_offset=-100,
        y_offset=0
    ):
        self.corner_width = corner_width
        self.corner_height = corner_height
        self.tile_width = tile_width
        self.tile_height = tile_height
        self.tiles_per_side = tiles_per_side
        self.render_scale = render_scale

        self.x_offset = x_offset
        self.y_offset = y_offset

        self.board_size = (2 * self.corner_width + self.tiles_per_side * self.tile_width)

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
        self.board_surface = self.load_board()

## For loading corner images
def prepare_corner(corner_name):
    svg_path = f"assets/corners/{corner_name}.svg"

    png_data = resvg.svg_to_bytes(
        svg_path=svg_path,
        width=self.corner_width * self.render_scale,
        height=self.corner_height * self.render_scale
    )

    image = pygame.image.load(io.BytesIO(png_data)).convert_alpha()
    image = pygame.transform.smoothscale(image, (self.corner_width, self.corner_height))
    return image

## For loading tile images *duh*
def prepare_tile(tile_name):
    svg_path = f"assets/tiles/{tile_name}.svg"

    png_data = resvg.svg_to_bytes(
        svg_path=svg_path,
        width=self.tile_width * self.render_scale,
        height=self.tile_height * self.render_scale
    )

    image = pygame.image.load(io.BytesIO(png_data)).convert_alpha()
    image = pygame.transform.smoothscale(image, (self.tile_width, self.tile_height))
    return image

def load_board(self):
    board_surface = pygame.Surface((self.board_size, self.board_size), pygame.SRCALPHA)

    # Prepare corner and tile images
    corner_image = prepare_corner("GO")

    top_y = self.y_offset
    bottom_y = (self.board_size - self.corner_height) + self.y_offset

    left_x = self.x_offset
    right_x = (self.board_size - self.corner_width) + self.x_offset

    for i in range(self.tiles_per_side):
        tile_image = prepare_tile(self.tile_paths[str(i + 1)]["path"])

        x = (self.corner_width + i * self.tile_width) + self.x_offset
        y = (self.corner_height + i * self.tile_width) + self.y_offset

        bottom_tile = tile_image
        top_tile = pygame.transform.rotate(tile_image, 180)
        right_tile = pygame.transform.rotate(tile_image, 90)
        left_tile = pygame.transform.rotate(tile_image, -90)

        # Blit tiles to the board surface
        board_surface.blit(bottom_tile, (x, bottom_y))
        board_surface.blit(top_tile, (x, top_y))
        board_surface.blit(right_tile, (right_x, y))
        board_surface.blit(left_tile, (left_x, y))

    # Blit corners to the board surface
    board_surface.blit(corner_image, (left_x, top_y))  # Top-left corner
    board_surface.blit(pygame.transform.rotate(corner_image, 90), (right_x, top_y))  # Top-right corner
    board_surface.blit(pygame.transform.rotate(corner_image, 180), (right_x, bottom_y))  # Bottom-right corner
    board_surface.blit(pygame.transform.rotate(corner_image, -90), (left_x, bottom_y))  # Bottom-left corner

    return board_surface