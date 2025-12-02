import pygame
import random
import os

width = 800
height = 800
fps = 40

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Test Game")
clock = pygame.time.Clock()

game_folder = os.path.dirname(__file__)
img_folder = os.path.join(game_folder,'img')
player_img = pygame.image.load(os.path.join(img_folder, 'p1_jump.png')).convert()

class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = player_img
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.rect.center = (width // 2, height // 2)

    def update(self):
        self.rect.x += 5
        if self.rect.left > width:
            self.rect.right = 0
        if self.rect.top > height:
            self.rect.bottom = 0
        

all_sprites = pygame.sprite.Group()
player = Player()
all_sprites.add(player)

running = True

while running:
    clock.tick(fps)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
    
    # Update
    all_sprites.update()

    # Draw / render
    screen.fill(BLUE)

    all_sprites.draw(screen)
    pygame.display.flip()

pygame.quit()