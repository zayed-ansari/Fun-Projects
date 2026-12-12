import pygame 
import numpy as np 

pygame.init()

WIDTH, HEIGHT = 1000, 700
NUM_PARTICLES = 3000
SPEED = 5000

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Vector Field")

clock = pygame.time.Clock()

# Random starting positions
x = np.random.uniform(0, WIDTH, NUM_PARTICLES)
y = np.random.uniform(0, HEIGHT, NUM_PARTICLES)


colors = np.random.randint(
    80, 256, size=(NUM_PARTICLES, 4)
).tolist()


# Fading trails 
fade = pygame.Surface((WIDTH, HEIGHT))
fade.fill((5,5,15))
fade.set_alpha(5)

screen.fill((5, 5, 15))

running = True
t = 0.0
while running:
    dt = min(clock.tick(60) / 1000, 0.01)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Centered, scaled coordinates 
    nx = (x - WIDTH / 2)  / 200
    ny = (y - HEIGHT / 2) / 200

    # Vector field equations 
    t += dt * 2

    angle = (
        np.sin(nx * 3 + t)
        * np.cos(ny * 3 - t)
        * 2 * np.pi
    )

    vx = np.cos(angle)
    vy = np.sin(angle)
    # Update the particle positions 
    x += vx * SPEED * dt
    y += vy * SPEED * dt

    # Rendering 
    screen.blit(fade, (0,0))

    for i  in range(NUM_PARTICLES):
        pygame.draw.circle(
            screen, 
            colors[i],
            (int(x[i]), int(y[i])),
            1

        )
    pygame.display.flip()

pygame.quit()
