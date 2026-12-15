
import pygame
import moderngl
import numpy as np
import math
import os

pygame.init()

WIDTH, HEIGHT = 800, 600
TEXTURE_SIZE = 256

pygame.display.gl_set_attribute(
    pygame.GL_CONTEXT_MAJOR_VERSION, 3
)
pygame.display.gl_set_attribute(
    pygame.GL_CONTEXT_MINOR_VERSION, 3
)
pygame.display.gl_set_attribute(
    pygame.GL_CONTEXT_PROFILE_MASK,
    pygame.GL_CONTEXT_PROFILE_CORE
)

screen = pygame.display.set_mode(
    (WIDTH, HEIGHT),
    pygame.OPENGL | pygame.DOUBLEBUF
)

pygame.display.set_caption("3D Dice")

ctx = moderngl.create_context()
ctx.enable(moderngl.DEPTH_TEST)

# ---------- Shaders ----------

vertex_shader = """
#version 330

in vec3 in_position;
in vec2 in_uv;

out vec2 uv;

uniform mat4 mvp;

void main() {
    gl_Position = mvp * vec4(in_position, 1.0);
    uv = in_uv;
}
"""

fragment_shader = """
#version 330

in vec2 uv;

out vec4 fragColor;

uniform sampler2D face_texture;

void main() {
    fragColor = texture(face_texture, uv);
}
"""

program = ctx.program(
    vertex_shader=vertex_shader,
    fragment_shader=fragment_shader
)


faces = [
    # +X = 1
    (1, [
        (1,-1,-1),
        (1,1,-1),
        (1,1,1),
        (1,-1,1)
    ]),

    # -X = 6
    (6, [
        (-1,-1,1),
        (-1,1,1),
        (-1,1,-1),
        (-1,-1,-1)
    ]),

    # +Y = 2
    (2, [
        (-1,1,-1),
        (-1,1,1),
        (1,1,1),
        (1,1,-1)
    ]),

    # -Y = 5
    (5, [
        (-1,-1,1),
        (-1,-1,-1),
        (1,-1,-1),
        (1,-1,1)
    ]),

    # +Z = 3
    (3, [
        (-1,-1,1),
        (1,-1,1),
        (1,1,1),
        (-1,1,1)
    ]),

    # -Z = 4
    (4, [
        (1,-1,-1),
        (-1,-1,-1),
        (-1,1,-1),
        (1,1,-1)
    ])
]

uv_coords = [
    (0, 0),
    (1, 0),
    (1, 1),
    (0, 1)
]

face_vaos = []
buffers = []

for number, corners in faces:

    a, b, c, d = corners

    vertices = []

    face_vertices = [
        (a, uv_coords[0]),
        (b, uv_coords[1]),
        (c, uv_coords[2]),

        (a, uv_coords[0]),
        (c, uv_coords[2]),
        (d, uv_coords[3])
    ]

    for point, uv in face_vertices:
        vertices.extend((*point, *uv))

    vertices = np.array(vertices, dtype='f4')

    vbo = ctx.buffer(vertices.tobytes())
    buffers.append(vbo)

    vao = ctx.vertex_array(
        program,
        [(vbo, '3f 2f', 'in_position', 'in_uv')]
    )

    face_vaos.append((number, vao))



textures = {}

for number in range(1, 7):

    path = f"assets/textures/dice_{number}.png"

    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Missing dice texture: {path}"
        )

    image = pygame.image.load(path).convert_alpha()

    image = pygame.transform.smoothscale(
        image,
        (TEXTURE_SIZE, TEXTURE_SIZE)
    )

    texture = ctx.texture(
        image.get_size(),
        4,
        pygame.image.tostring(image, "RGBA", True)
    )

    texture.filter = (
        moderngl.LINEAR,
        moderngl.LINEAR
    )

    textures[number] = texture

def perspective(fov, aspect, near, far):

    f = 1 / math.tan(fov / 2)

    return np.array([
        [f/aspect, 0, 0, 0],
        [0, f, 0, 0],
        [0, 0, (far+near)/(near-far),
         (2*far*near)/(near-far)],
        [0, 0, -1, 0]
    ], dtype='f4')


def rotation_x(angle):

    c, s = math.cos(angle), math.sin(angle)

    return np.array([
        [1, 0, 0, 0],
        [0, c, -s, 0],
        [0, s, c, 0],
        [0, 0, 0, 1]
    ], dtype='f4')


def rotation_y(angle):

    c, s = math.cos(angle), math.sin(angle)

    return np.array([
        [c, 0, s, 0],
        [0, 1, 0, 0],
        [-s, 0, c, 0],
        [0, 0, 0, 1]
    ], dtype='f4')

clock = pygame.time.Clock()

angle_x = 0
angle_y = 0

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # Rotation
    angle_x += 0.01
    angle_y += 0.015

    # Clear screen
    ctx.clear(0.08, 0.08, 0.10)

    ctx.viewport = (0, 0, WIDTH, HEIGHT)

    # Projection
    proj = perspective(
        math.radians(60),
        WIDTH / HEIGHT,
        0.1,
        100
    )

    view = np.eye(4, dtype='f4')
    view[2, 3] = -5

    model = rotation_x(angle_x) @ rotation_y(angle_y)

    mvp = proj @ view @ model

    program['mvp'].write(np.ascontiguousarray(mvp.T).tobytes()) # type: ignore

    # Render each textured face
    for number, vao in face_vaos:

        textures[number].use(location=0)

        program['face_texture'].value = 0 # type: ignore

        vao.render(moderngl.TRIANGLES)

    pygame.display.flip()

    clock.tick(60)

for number, vao in face_vaos:
    vao.release()

for buffer in buffers:
    buffer.release()

for texture in textures.values():
    texture.release()

program.release()

pygame.quit()
