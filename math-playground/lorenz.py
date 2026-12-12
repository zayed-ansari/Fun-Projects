import pygame
import numpy as np
from collections import deque

pygame.init()

WIDTH, HEIGHT = 1000, 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lorenz Attractor")

clock = pygame.time.Clock()

# math constats
sigma = 10
rho = 20
beta = 14 / 4

# Initial postion in 3D space
x,y,z = 0.1, 0.0, 0.0

dt = 0.005

scale = 12
angle = 0.0

points = deque(maxlen=8000)

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # calc the lorenz equations
    for _ in range(15):

        dx = sigma * (y - x)
        dy = x * (rho - z) + y  
        dz = x * y - beta * z

        x += dx * dt
        y += dy * dt
        z += dz * dt
        points.append((x,y,z))

        screen.fill((5,5,15))

    angle += 0.005

    screen.fill((5,5,15))

    projected = []

    # Rotate and project 3D points onto a 2d screen
    for px, py, pz in points:

        rx = px * np.cos(angle) - py * np.sin(angle)
        ry = px * np.sin(angle) + py * np.cos(angle)

        sx = WIDTH / 2 + rx * scale
        sy = HEIGHT / 2 - (pz - 25) * scale + ry * 3

        projected.append((sx, sy))

    if len(projected) > 1:
        pygame.draw.aalines(
            screen,
            (0, 220, 200),
            False,
            projected
        )

    pygame.display.flip()

pygame.quit()