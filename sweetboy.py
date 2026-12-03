import pygame
import random
import sys

pygame.init()

# Screen
WIDTH = 900
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sweet Boy - Floating Lyrics")

clock = pygame.time.Clock()

# Colors
BACKGROUND = (12, 12, 22)
BOX_COLOR = (38, 38, 58)
BORDER_COLOR = (120, 120, 145)
TEXT_COLOR = (255, 255, 255)

# Font
font = pygame.font.SysFont("Arial", 25, bold=True)

# Lyrics
lyrics = [
    "Can we go home now?",
    "It's getting later, baby",
    "Can we go home now?",
    "You think it's time to give up",
    "We're on our own now, no place to drive you crazy",
    "Don't share a home now",
    "I'm okay 'til tonight"
]

# SETTINGS
BOX_GAP = 2.5        # seconds between new boxes
TYPE_TIME = 0.8      # seconds to type a complete lyric
FLOAT_SPEED = 25     # slower upward movement


class LyricBox:

    def __init__(self, text):

        self.text = text

        # Box size
        self.width = min(max(320, len(text) * 14 + 80), 800)
        self.height = 70

        # Random horizontal position
        self.x = random.randint(
            40,
            WIDTH - self.width - 40
        )

        # Start around the middle,
        # but not exactly at the same height every time
        self.y = random.randint(320, 390)

        # Typing
        self.display_text = ""
        self.index = 0
        self.timer = 0.0

        # Calculate typing speed
        self.char_speed = TYPE_TIME / max(len(text), 1)

    def update(self, dt):

        # Move box upward
        self.y -= FLOAT_SPEED * dt

        # Type the lyric
        if self.index < len(self.text):

            self.timer += dt

            while (
                self.timer >= self.char_speed
                and self.index < len(self.text)
            ):

                self.timer -= self.char_speed

                self.display_text += self.text[self.index]

                self.index += 1

    def draw(self, surface):

        rect = pygame.Rect(
            int(self.x),
            int(self.y),
            self.width,
            self.height
        )

        # Box
        pygame.draw.rect(
            surface,
            BOX_COLOR,
            rect,
            border_radius=18
        )

        # Border
        pygame.draw.rect(
            surface,
            BORDER_COLOR,
            rect,
            2,
            border_radius=18
        )

        # Text
        text_surface = font.render(
            self.display_text,
            True,
            TEXT_COLOR
        )

        text_rect = text_surface.get_rect(
            center=rect.center
        )

        surface.blit(
            text_surface,
            text_rect
        )


# Store boxes
boxes = []

current_lyric = 0

# Start timer
time_since_last_box = BOX_GAP


# Main loop
running = True

while running:

    dt = clock.tick(60) / 1000.0

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

    # Create a new box
    time_since_last_box += dt

    if time_since_last_box >= BOX_GAP:

        boxes.append(
            LyricBox(lyrics[current_lyric])
        )

        current_lyric += 1

        if current_lyric >= len(lyrics):
            current_lyric = 0

        time_since_last_box = 0


    # Update boxes
    for box in boxes:
        box.update(dt)


    # Remove boxes that leave screen
    boxes = [
        box for box in boxes
        if box.y + box.height > 0
    ]


    # Background
    screen.fill(BACKGROUND)


    # Draw boxes
    for box in boxes:
        box.draw(screen)


    pygame.display.flip()


pygame.quit()
sys.exit()