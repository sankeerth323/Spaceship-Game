#Template

import pygame
import random

width = 360
height = 480
fps = 40

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# initialize pygame and create window
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Test Game")
clock = pygame.time.Clock()

# Game loop
running = True

while running:

    # keep loop running at the right speed
    clock.tick(fps)

    # Process input (events)

    for event in pygame.event.get():

        # check for closing window
        if event.type == pygame.QUIT:
            running = False
    
    # Update

    # Draw / render
    
    screen.fill(RED)
    # *after* drawing everything, flip the display
    pygame.display.flip()

pygame.quit()