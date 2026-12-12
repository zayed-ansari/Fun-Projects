import pygame 
import numpy as np 

pygame.init()

WIDTH, HEIGHT = 1000, 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("MATH PLAYGROUND")

clock = pygame.time.Clock()

cx, cy = WIDTH / 2, HEIGHT / 2

radius = 300
theta = 0.0
speed  = 3
points = []
running = True

while running:
    dt  = clock.tick(60) / 1000 # limits rendering to approx 60 fps and gives us the elapsed time in seconds

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Mathematics 
    x = cx + radius * np.cos(3*theta + 0.00)
    y = cy + radius * np.sin(theta + 4.4)
    points.append((x, y))

    if len(points) > 150:
        points.pop(0)
    theta += speed *dt 
    # here increasing the angle every frame will change the particle's postion
    # Rendering 
    screen.fill((5,5,15))
    if len(points) >= 2:
        pygame.draw.aalines(screen, (0, 180, 140), False, points)


    pygame.draw.circle(screen, (100, 255, 200),
                       (x,y), 5)
    # points must be a list of (x, y) tuples with at least 2 points

    pygame.display.flip()

pygame.quit()