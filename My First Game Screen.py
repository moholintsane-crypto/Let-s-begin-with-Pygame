import pygame
import sys

# Initialize Pygame
pygame.init()

# Set screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Set the window title
pygame.display.set_caption("My First Game Screen")

# Game Loop
running = True
while running:
    # 1. Event Handling (Check for clicks/keys)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Game Logic (Update movement/scores here)

    # 3. Drawing (Fill background and draw shapes)
    screen.fill((0, 0, 0))  # Fill screen with black (RGB)

    # Update the display
    pygame.display.flip()

# Cleanly exit
pygame.quit()
sys.exit()
