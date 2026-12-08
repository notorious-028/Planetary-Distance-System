
import pygame
import math

pygame.init()

# Window settings
WIDTH = 1100
HEIGHT = 750

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Planetary Distance System")

clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("Arial", 17)
title_font = pygame.font.SysFont("Arial", 25)
small_font = pygame.font.SysFont("Arial", 14)

# Colors
BLACK = (5, 5, 20)
WHITE = (255, 255, 255)
YELLOW = (255, 210, 0)
GREEN = (0, 255, 120)
BLUE = (60, 130, 255)
RED = (255, 70, 70)
GREY = (100, 100, 110)

# Solar system center
CENTER_X = 520
CENTER_Y = 365

# Planet data:
# Name: orbital radius, orbital period, color, size
planets = {
    "Mercury": (65, 0.24, (170, 170, 170), 6),
    "Venus": (105, 0.62, (220, 180, 100), 9),
    "Earth": (150, 1.0, BLUE, 10),
    "Mars": (195, 1.88, RED, 8),
    "Jupiter": (250, 11.86, (255, 160, 70), 15),
    "Saturn": (305, 29.46, (220, 190, 130), 13),
    "Uranus": (350, 84, (100, 220, 220), 11),
    "Neptune": (395, 165, (80, 100, 255), 11)
}

# Initial planetary angles
angles = {
    name: 0.0 for name in planets
}

# Controls
selected = "Mars"
simulation_speed = 1.0
radar_active = True
paused = False

# Key mapping
key_planets = {
    pygame.K_1: "Mercury",
    pygame.K_2: "Venus",
    pygame.K_3: "Mars",
    pygame.K_4: "Jupiter",
    pygame.K_5: "Saturn",
    pygame.K_6: "Uranus",
    pygame.K_7: "Neptune"
}


def draw_text(text, x, y, color=WHITE, selected_font=font):
    image = selected_font.render(str(text), True, color)
    screen.blit(image, (x, y))


def get_distance(pos1, pos2):
    dx = pos1[0] - pos2[0]
    dy = pos1[1] - pos2[1]
    return math.sqrt(dx ** 2 + dy ** 2)


def draw_planet(name, x, y, color, size):

    pygame.draw.circle(
        screen,
        color,
        (int(x), int(y)),
        size
    )

    # Highlight selected planet
    if name == selected:

        pygame.draw.circle(
            screen,
            GREEN,
            (int(x), int(y)),
            size + 6,
            2
        )

    draw_text(
        name,
        int(x) + 12,
        int(y) + 10,
        color
    )


def draw_radar(earth, target):

    if not radar_active:
        return

    # Earth-to-target connection
    pygame.draw.line(
        screen,
        GREEN,
        earth,
        target,
        2
    )

    # Mark signal endpoints
    pygame.draw.circle(screen, GREEN, earth, 15, 1)
    pygame.draw.circle(screen, GREEN, target, 15, 1)


def draw_information(distance):

    pygame.draw.rect(
        screen,
        (20, 25, 45),
        (15, 15, 360, 245),
        border_radius=12
    )

    draw_text(
        "PLANETARY DISTANCE SYSTEM",
        30,
        30,
        YELLOW,
        title_font
    )

    draw_text(f"Selected Planet: {selected}", 30, 85)

    draw_text(
        f"Simulation Distance: {distance:.2f} units",
        30,
        115
    )

    draw_text(
        f"Simulation Speed: {simulation_speed:.2f}x",
        30,
        145
    )

    draw_text(
        f"Radar Connection: {'ON' if radar_active else 'OFF'}",
        30,
        175,
        GREEN if radar_active else RED
    )

    draw_text(
        f"Simulation: {'PAUSED' if paused else 'RUNNING'}",
        30,
        205
    )


# Main simulation loop
running = True

while running:

    clock.tick(60)

    screen.fill(BLACK)

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key in key_planets:
                selected = key_planets[event.key]

            elif event.key == pygame.K_UP:
                simulation_speed *= 1.5

            elif event.key == pygame.K_DOWN:
                simulation_speed /= 1.5

            elif event.key == pygame.K_SPACE:
                radar_active = not radar_active

            elif event.key == pygame.K_p:
                paused = not paused

    # Sun
    pygame.draw.circle(
        screen,
        YELLOW,
        (CENTER_X, CENTER_Y),
        24
    )

    draw_text("SUN", CENTER_X - 18, CENTER_Y + 32, YELLOW)

    # Store positions
    positions = {}

    # Draw orbital paths
    for name, (radius, period, color, size) in planets.items():

        pygame.draw.circle(
            screen,
            GREY,
            (CENTER_X, CENTER_Y),
            radius,
            1
        )

        # Update planet angle
        if not paused:
            angles[name] += (
                0.001 / period
            ) * simulation_speed

        # Calculate position
        x = CENTER_X + radius * math.cos(angles[name])
        y = CENTER_Y + radius * math.sin(angles[name])

        positions[name] = (int(x), int(y))

    # Earth position
    earth = positions["Earth"]

    # Selected planet position
    target = positions[selected]

    # Draw connection first so planets remain visible
    draw_radar(earth, target)

    # Draw all planets
    for name, (radius, period, color, size) in planets.items():

        x, y = positions[name]

        draw_planet(name, x, y, color, size)

    # Calculate illustrative screen distance
    distance = get_distance(earth, target)

    # Information panel
    draw_information(distance)

    # Instructions
    pygame.draw.rect(
        screen,
        (20, 25, 45),
        (15, HEIGHT - 100, WIDTH - 30, 80),
        border_radius=10
    )

    draw_text(
        "SELECT PLANET: 1 Mercury | 2 Venus | 3 Mars | 4 Jupiter",
        30,
        HEIGHT - 85
    )

    draw_text(
        "5 Saturn | 6 Uranus | 7 Neptune",
        30,
        HEIGHT - 60
    )

    draw_text(
        "UP/DOWN: Speed | SPACE: Radar | P: Pause | Close: Exit",
        30,
        HEIGHT - 35
    )

    pygame.display.flip()


pygame.quit()
