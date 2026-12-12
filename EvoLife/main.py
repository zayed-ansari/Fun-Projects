
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 1000, 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("EvoLife - Survival")

clock = pygame.time.Clock()
font = pygame.font.SysFont("monospace", 18)

BACKGROUND = (15, 20, 25)


class Food:
    def __init__(self):
        self.pos = pygame.Vector2(
            random.randint(10, WIDTH - 10),
            random.randint(10, HEIGHT - 10)
        )
        self.size = 3
        self.energy = 30

    def draw(self, screen):
        pygame.draw.circle(
            screen, (80, 220, 100),
            self.pos, self.size
        )


class Creature:
    def __init__(self):
        self.pos = pygame.Vector2(
            random.randint(10, WIDTH - 10),
            random.randint(10, HEIGHT - 10)
        )

        self.size = 6
        self.speed = random.uniform(0.5, 2.5)
        self.vision = random.uniform(30, 100)
        self.energy = 100

        self.direction = pygame.Vector2(1, 0).rotate(
            random.uniform(0, 360)
        )

        self.color = (80, 160, 255)

    def find_food(self, foods):
        nearest = None
        min_distance = self.vision

        for food in foods:
            distance = self.pos.distance_to(food.pos)

            if distance < min_distance:
                nearest = food
                min_distance = distance

        return nearest

    def move(self, foods):
        target = self.find_food(foods)

        if target is not None:
            offset = target.pos - self.pos

            if offset.length() > 0:
                self.direction = offset.normalize()

        else:
            # Wander while searching for food
            self.direction = self.direction.rotate(
                random.uniform(-10, 10)
            )

        self.pos += self.direction * self.speed

        # Movement consumes energy
        self.energy -= 0.05 + self.speed * 0.04

        # World boundaries
        if self.pos.x <= self.size or self.pos.x >= WIDTH - self.size:
            self.direction.x *= -1

        if self.pos.y <= self.size or self.pos.y >= HEIGHT - self.size:
            self.direction.y *= -1

        self.pos.x = max(self.size, min(WIDTH - self.size, self.pos.x))
        self.pos.y = max(self.size, min(HEIGHT - self.size, self.pos.y))

    def eat(self, foods):
        for food in foods[:]:
            if self.pos.distance_to(food.pos) <= self.size + food.size:
                self.energy = min(100, self.energy + food.energy)
                foods.remove(food)
                break

    def draw(self, screen):
        pygame.draw.circle(
            screen, self.color, self.pos, self.size
        )

        # Energy bar
        x = int(self.pos.x) - 10
        y = int(self.pos.y) - 12

        pygame.draw.rect(screen, (60, 60, 60), (x, y, 20, 3))

        pygame.draw.rect(
            screen, (80, 220, 100),
            (x, y, int(20 * max(0, self.energy) / 100), 3)
        )


creatures = [Creature() for _ in range(100)]
foods = [Food() for _ in range(80)]

frame = 0
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BACKGROUND)

    frame += 1

    # Spawn food every 10 frames
    if frame % 10 == 0 and len(foods) < 300:
        foods.append(Food())

    for creature in creatures:
        creature.move(foods)
        creature.eat(foods)

    # Remove dead creatures
    creatures = [
        c for c in creatures if c.energy > 0
    ]

    for food in foods:
        food.draw(screen)

    for creature in creatures:
        creature.draw(screen)

    stats = font.render(
        f"Alive: {len(creatures)} | "
        f"Dead: {100 - len(creatures)} | "
        f"Food: {len(foods)}",
        True, (220, 220, 220)
    )

    screen.blit(stats, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
