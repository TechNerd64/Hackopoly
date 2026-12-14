import pygame
import moderngl
import numpy as np
import math

pygame.init()

WIDTH, HEIGHT = 800, 600

pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MAJOR_VERSION, 3)
pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MINOR_VERSION, 3)
pygame.display.gl_set_attribute(pygame.GL_CONTEXT_PROFILE_MASK, pygame.GL_CONTEXT_PROFILE_CORE)

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.OPENGL | pygame.DOUBLEBUF)

pygame.display.set_caption("3D Dice")

ctx = moderngl.create_context()
ctx.enable(moderngl.DEPTH_TEST)

# Vertex shader
vertex_shader = """
#version 330

in vec3 in_position;
in vec3 in_color;

out vec3 color;

uniform mat4 mvp;

void main() {
    gl_Position = mvp * vec4(in_position, 1.0);
    color = in_color;
}
"""

# fragment shader
fragment_shader = """
#version 330

in vec3 color;

out vec4 fragColor;

void main() {
    fragColor = vec4(color, 1.0);
}
"""

program = ctx.program(vertex_shader=vertex_shader, fragment_shader=fragment_shader)

faces = [
    ((1, 0, 0), [
        (1,-1,-1), (1,1,-1), (1,1,1), (1,-1,1)
    ]),
    ((0, 1, 0), [
        (-1,-1,1), (-1,1,1), (-1,1,-1), (-1,-1,-1)
    ]),
    ((0, 0, 1), [
        (-1,1,-1), (-1,1,1), (1,1,1), (1,1,-1)
    ]),
    ((1, 1, 0), [
        (-1,-1,1), (-1,-1,-1), (1,-1,-1), (1,-1,1)
    ]),
    ((1, 0, 1), [
        (-1,-1,1), (1,-1,1), (1,1,1), (-1,1,1)
    ]),
    ((0, 1, 1), [
        (1,-1,-1), (-1,-1,-1), (-1,1,-1), (1,1,-1)
    ])
]

vertices = []

for color, corners in faces:
    a, b, c, d = corners

    for point in [a, b, c, a, c, d]:
        vertices.extend((*point, *color))

vertices = np.array(vertices, dtype='f4')

vbo = ctx.buffer(vertices.tobytes())

vao = ctx.vertex_array(
    program,
    [(vbo, '3f 3f', 'in_position', 'in_color')]
)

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

    angle_x += 0.01
    angle_y += 0.015

    ctx.clear(0.08, 0.08, 0.10)
    ctx.viewport = (0, 0, WIDTH, HEIGHT)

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

    program['mvp'].write( # type: ignore
        np.ascontiguousarray(mvp.T).tobytes()
    )

    vao.render(moderngl.TRIANGLES)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
