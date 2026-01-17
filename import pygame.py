import pygame
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My First Game")

# Colors (RGB)
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill background
    screen.fill(BLUE)

    # Update display
    pygame.display.update()

# Quit pygame
pygame.quit()
sys.exit()



