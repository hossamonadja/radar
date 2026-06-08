import pygame
import math
import random

# -----------------------------
# Initialisation
# -----------------------------

pygame.init()

WIDTH = 1000
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Radar Tactical Simulator")

clock = pygame.time.Clock()

# Couleurs

BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 80, 0)
LIME = (100, 255, 100)

# Radar

CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2
RADAR_RADIUS = 300

angle = 0

font = pygame.font.SysFont("Consolas", 18)

# -----------------------------
# Classe Target
# -----------------------------

class Target:

    def __init__(self):

        r = random.randint(50, RADAR_RADIUS)

        a = random.uniform(0, math.pi * 2)

        self.x = CENTER_X + r * math.cos(a)
        self.y = CENTER_Y + r * math.sin(a)

        self.vx = random.uniform(-1.5, 1.5)
        self.vy = random.uniform(-1.5, 1.5)

    def move(self):

        self.x += self.vx
        self.y += self.vy

        dx = self.x - CENTER_X
        dy = self.y - CENTER_Y

        distance = math.sqrt(dx**2 + dy**2)

        if distance > RADAR_RADIUS:

            self.vx *= -1
            self.vy *= -1

    def draw(self):

        pygame.draw.circle(
            screen,
            GREEN,
            (int(self.x), int(self.y)),
            4
        )

# -----------------------------
# Création cibles
# -----------------------------

targets = [Target() for _ in range(20)]

# -----------------------------
# Boucle principale
# -----------------------------

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK)

    # Cercles radar

    for r in [75, 150, 225, 300]:

        pygame.draw.circle(
            screen,
            DARK_GREEN,
            (CENTER_X, CENTER_Y),
            r,
            1
        )

    # Axes

    pygame.draw.line(
        screen,
        DARK_GREEN,
        (CENTER_X - RADAR_RADIUS, CENTER_Y),
        (CENTER_X + RADAR_RADIUS, CENTER_Y)
    )

    pygame.draw.line(
        screen,
        DARK_GREEN,
        (CENTER_X, CENTER_Y - RADAR_RADIUS),
        (CENTER_X, CENTER_Y + RADAR_RADIUS)
    )

    # Faisceau radar

    beam_x = CENTER_X + RADAR_RADIUS * math.cos(math.radians(angle))
    beam_y = CENTER_Y + RADAR_RADIUS * math.sin(math.radians(angle))

    pygame.draw.line(
        screen,
        LIME,
        (CENTER_X, CENTER_Y),
        (beam_x, beam_y),
        3
    )

    # Cibles

    for target in targets:

        target.move()

        dx = target.x - CENTER_X
        dy = target.y - CENTER_Y

        target_angle = (
            math.degrees(math.atan2(dy, dx))
        ) % 360

        diff = abs(target_angle - angle)

        if diff > 180:
            diff = 360 - diff

        if diff < 4:

            pygame.draw.circle(
                screen,
                LIME,
                (int(target.x), int(target.y)),
                8,
                2
            )

            distance = int(
                math.sqrt(dx**2 + dy**2)
            )

            txt = font.render(
                f"{distance} km",
                True,
                LIME
            )

            screen.blit(
                txt,
                (target.x + 10, target.y)
            )

        target.draw()

    # Informations

    info = font.render(
        f"TRACKS : {len(targets)}",
        True,
        GREEN
    )

    screen.blit(info, (20, 20))

    # Rotation radar

    angle += 1

    if angle >= 360:
        angle = 0

    pygame.display.flip()

pygame.quit()