import pygame
import numpy as np

pygame.init()

WIDTH, HEIGHT = 1000, 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mathematical Particles")

clock = pygame.time.Clock()

cx, cy = WIDTH / 2, HEIGHT / 2

NUM_PARTICLES = 1000
radius = 280
speed = 1.8

theta = np.linspace(
    0, 2 * np.pi, NUM_PARTICLES, endpoint=False
)

colors = np.random.randint(
    80, 256, size=(NUM_PARTICLES, 3)
)

running = True

fade = pygame.Surface((WIDTH, HEIGHT))
fade.fill((10, 5, 20))
fade.set_alpha(100)

screen.fill((5, 5, 15))
while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Mathematics
    x = cx + radius * np.cos(theta * 5)
    y = cy + radius * np.sin(theta * 2.4)

    theta += speed * dt

    # Rendering
    screen.blit(fade,(0,0))

    for i in range(NUM_PARTICLES):
        pygame.draw.circle(
            screen,
            colors[i].tolist(),
            (x[i], y[i]),
            3
        )

    pygame.display.flip()

pygame.quit()