import pygame
import numpy as np
from collections import deque

pygame.init()

WIDTH, HEIGHT = 1100, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Butterfly Effect - Lorenz Attractor")

clock = pygame.time.Clock()
font = pygame.font.SysFont("monospace", 22)

# Lorenz constants
sigma = 10.0
rho = 28.0
beta = 8.0 / 3.0

# Two almost-identical starting points
x1, y1, z1 = 0.1, 0.0, 0.0
x2, y2, z2 = 0.100001, 0.0, 0.0

dt = 0.005
scale = 13

# Store trails
points1 = deque(maxlen=3500)
points2 = deque(maxlen=3500)

simulation_time = 0.0

# Optional auto-reset so it keeps looking clean
RESET_TIME = 35.0

def lorenz_step(x, y, z, dt):
    dx = sigma * (y - x)
    dy = x * (rho - z) - y
    dz = x * y - beta * z

    x += dx * dt
    y += dy * dt
    z += dz * dt
    return x, y, z

def project(px, py, pz):
    """
    Simple 2D projection using x and z mainly.
    This keeps the butterfly shape very clear.
    """
    sx = WIDTH / 2 + px * scale
    sy = HEIGHT / 2 - (pz - 25) * scale
    return int(sx), int(sy)

def reset():
    global x1, y1, z1, x2, y2, z2, simulation_time
    x1, y1, z1 = 0.1, 0.0, 0.0
    x2, y2, z2 = 0.100001, 0.0, 0.0
    points1.clear()
    points2.clear()
    simulation_time = 0.0

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset()

    # Do multiple math steps per frame for smoother buildup
    for _ in range(10):
        x1, y1, z1 = lorenz_step(x1, y1, z1, dt)
        x2, y2, z2 = lorenz_step(x2, y2, z2, dt)

        points1.append((x1, y1, z1))
        points2.append((x2, y2, z2))

        simulation_time += dt

    # Auto reset after some time
    if simulation_time > RESET_TIME:
        reset()

    screen.fill((5, 5, 15))

    # Draw trails
    projected1 = [project(px, py, pz) for px, py, pz in points1]
    projected2 = [project(px, py, pz) for px, py, pz in points2]

    if len(projected1) > 1:
        pygame.draw.aalines(screen, (0, 230, 220), False, projected1)

    if len(projected2) > 1:
        pygame.draw.aalines(screen, (255, 110, 180), False, projected2)

    # Draw current particle positions
    p1 = project(x1, y1, z1)
    p2 = project(x2, y2, z2)

    pygame.draw.circle(screen, (0, 255, 220), p1, 5)
    pygame.draw.circle(screen, (255, 110, 180), p2, 5)

    # Measure separation in 3D
    separation = np.sqrt((x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2)

    # Labels
    text1 = font.render(f"Time: {simulation_time:.2f}", True, (220, 220, 220))
    text2 = font.render(f"Separation: {separation:.6f}", True, (220, 220, 220))
    text3 = font.render("Cyan: particle A", True, (0, 230, 220))
    text4 = font.render("Pink: particle B", True, (255, 110, 180))
    text5 = font.render("Press R to reset", True, (180, 180, 180))

    screen.blit(text1, (20, 20))
    screen.blit(text2, (20, 50))
    screen.blit(text3, (20, 90))
    screen.blit(text4, (20, 120))
    screen.blit(text5, (20, 160))

    pygame.display.flip()

pygame.quit()