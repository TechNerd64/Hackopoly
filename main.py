import pygame
import resvg_py as resvg
import io
import sys

pygame.init()

screen_width = 1200
screen_height = 675

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Hackopoly")
clock = pygame.time.Clock()

corner_width = 150
corner_height = 150
tile_width = 102
tile_height = 150
tiles_per_side = 9
board_size = (2 * corner_width+ tiles_per_side * tile_width)
render_scale = 3
scale = 1
x_offset = -100
y_offset = 0
background_color = (30, 30, 30)
rotation_angle = 0

tile_paths = {
    "1": {
        "path": "scratch-tile",
        "value": 50
    },
    "2": {
            "path": "personal-website",
            "value": 50
        },
    "3": {
            "path": "python",
            "value": 100
        },
    "4": {
            "path": "rust",
            "value": 100
        },
    "5": {
            "path": "java",
            "value": 100
        },
    "6": {
            "path": "pi",
            "value": 200
        },
    "7": {
            "path": "arduino",
            "value": 200
        },
    "8": {
            "path": "esp",
            "value": 300
        },
    "9": {
            "path": "linux",
            "value": 500
        },
    "10": {
            "path": "windows",
            "value": 500
        },
    "11": {
            "path": "evo",
            "value": 500
        },
    "12": {
            "path": "godot",
            "value": 750
        },
    "13": {
            "path": "pygame",
            "value": 750
        },
    "14": {
            "path": "turbowarp",
            "value": 750
        },
    "15": {
            "path": "git",
            "value": 1000
        },
    "16": {
            "path": "github",
            "value": 1000
        },
    "17": {
            "path": "vscode",
            "value": 1000
        },
    "18": {
            "path": "cpu",
            "value": 1000
        },
    "19": {
            "path": "gpu",
            "value": 1000
        },
    "20": {
            "path": "ram",
            "value": 2000
        },
    "21": {
            "path": "hq",
            "value": 3000
        },
    "22": {
            "path": "4",
            "value": 4
        },
    "chance": {
            "path": "chance",
            "value": 0
        }
}

def prepare_corner(corner_name):
    svg_path = f"assets/corners/{corner_name}.svg"

    png_data = resvg.svg_to_bytes(
        svg_path=svg_path,
        width=corner_width * render_scale,
        height=corner_height * render_scale
    )

    image = pygame.image.load(io.BytesIO(png_data)).convert_alpha()
    image = pygame.transform.smoothscale(image, (corner_width, corner_height))
    return image


def prepare_tile(tile_name):
    svg_path = f"assets/tiles/{tile_name}.svg"

    png_data = resvg.svg_to_bytes(
        svg_path=svg_path,
        width=tile_width * render_scale,
        height=tile_height * render_scale
    )

    image = pygame.image.load(io.BytesIO(png_data)).convert_alpha()
    image = pygame.transform.smoothscale(image, (tile_width, tile_height))
    return image


def load_board():
    board_surface = pygame.Surface((board_size, board_size),pygame.SRCALPHA)

    corner_image = prepare_corner("GO")
    tile_image = prepare_tile("scratch-tile")

    top_y = y_offset
    bottom_y = (board_size - corner_height) + y_offset

    left_x = x_offset
    right_x = (board_size - corner_width) + x_offset

    for i in range(tiles_per_side):
        tile_image = prepare_tile(tile_paths[str(i + 1)]["path"])
        x = (corner_width + i * tile_width) + x_offset
        y = (corner_height + i * tile_width) + y_offset
        bottom_tile = tile_image
        top_tile = pygame.transform.rotate(tile_image, 180)
        right_tile = pygame.transform.rotate(tile_image, 90)
        left_tile = pygame.transform.rotate(tile_image, -90)

        board_surface.blit(top_tile, (x, top_y))
        board_surface.blit(bottom_tile, (x, bottom_y))
        board_surface.blit(left_tile, (left_x, y))
        board_surface.blit(right_tile, (right_x, y))

    board_surface.blit(corner_image,(0, 0))
    board_surface.blit(pygame.transform.rotate(corner_image, 270), (board_size - corner_width, 0))
    board_surface.blit(pygame.transform.rotate(corner_image, 90), (0, board_size - corner_height))
    board_surface.blit(pygame.transform.rotate(corner_image, 180), (board_size - corner_width, board_size - corner_height))
    return board_surface


board_surface = load_board()

scaled_board_size = round(board_size * scale)

scaled_board = pygame.transform.smoothscale(board_surface, (scaled_board_size, scaled_board_size))

board_x = (screen_width - scaled_board_size) // 2
board_y = (screen_height - scaled_board_size) // 2

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(background_color)

    rotated_surface = pygame.transform.rotate(scaled_board, rotation_angle)
    rotated_rect = rotated_surface.get_rect(center=(screen_width // 2, screen_height // 2))
    screen.blit(rotated_surface, rotated_rect)

    # Get average FPS over the last 10 frames and draw it (stolen from google)
    font = pygame.font.Font(None, 36)
    fps = clock.get_fps()
    fps_text = font.render(f"FPS: {fps:.0f}", True, (0, 255, 0))
    screen.blit(fps_text, (10, 10))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
sys.exit()