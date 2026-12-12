import pygame
import numpy as np 

pygame.init()

WIDTH, HEIGHT = 1200, 800
NUM_STARS = 5000

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Galaxy Simulator")

clock = pygame.time.Clock()

# Appearance
BACKGROUND = (3, 3, 12)
STAR_COLOR_1 = (255, 40, 20)
STAR_COLOR_2 = (255, 200, 50)
CORE_COLOR = (255, 245, 180)

STAR_SIZE = 1
FADE_ALPHA = 30


# Physics 
G = 1.0
M = 500000

SOFTENING = 15
TIME_SCALE = 5

# Galaxy structure
NUM_ARMS = 3
GALAXY_RADIUS = 350 
TWIST = 0.015
SPREAD = 0.25

# Generate starting positions
r = np.random.uniform(
    25, GALAXY_RADIUS, NUM_STARS
)

arms = np.random.randint(0, NUM_ARMS, NUM_STARS)

theta = (
    arms * 2 * np.pi / NUM_ARMS
    + r * TWIST
    + np.random.normal(0, SPREAD, NUM_STARS)
)
x = r * np.cos(theta)
y = r * np.sin(theta)

# Initial orbital velocity
v = np.sqrt(
    G * M * r**2
    / (r**2 + SOFTENING**2)**1.5
)

vx = -v * np.sin(theta)
vy = v * np.cos(theta)

# Generate gradient colors
c1 = np.array(STAR_COLOR_1)
c2 = np.array(STAR_COLOR_2)

mix = np.random.uniform(0, 1, (NUM_STARS, 1))

colors = (
    c1 + mix * (c2 - c1)
).astype(int).tolist()

# Fading trails
fade = pygame.Surface((WIDTH, HEIGHT))
fade.fill(BACKGROUND)
fade.set_alpha(FADE_ALPHA)

screen.fill(BACKGROUND)

running = True

while running:
    dt = min(clock.tick(60) / 1000, 0.03)
    dt *= TIME_SCALE

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Distance from the central mass
    distance = np.sqrt(
        x**2 + y**2 + SOFTENING**2
    )

    # Gravitational acceleration
    ax = -G * M * x / distance**3
    ay = -G * M * y / distance**3

    # Update velocity
    vx += ax * dt
    vy += ay * dt

    # Update position
    x += vx * dt
    y += vy * dt

    # Rendering
    screen.blit(fade, (0, 0))

    sx = (x + WIDTH / 2).astype(int)
    sy = (y + HEIGHT / 2).astype(int)

    for i in range(NUM_STARS):
        pygame.draw.circle(
            screen,
            colors[i],
            (sx[i], sy[i]),
            STAR_SIZE
        )

    # Central mass
    pygame.draw.circle(
        screen,
        CORE_COLOR,
        (WIDTH // 2, HEIGHT // 2),
        8
    )

    pygame.display.flip()

pygame.quit()