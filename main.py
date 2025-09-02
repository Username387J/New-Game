import pygame
import random
import time
pygame.init()

pygame.display.set_caption("Space Game")
screen_width= 900
screen_height= 800
screen = pygame.display.set_mode([screen_width,screen_height])

def changebg(img):
    background = pygame.image.load(img)
    bg = pygame.transform.scale(background,(screen_width,screen_height))
    screen.blit(bg,(0,0))

class Ship(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("ship.png")
        self.image = pygame.image.transform(self.image,(40,40))
        self.rect = self.image.get_rect()

class Bolt(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("bolt.png")
        self.image = pygame.image.transform(self.image,(40,40))
        self.rect = self.image.get_rect()

class Orb(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("orb.png")
        self.image = pygame.image.transform(self.image,(40,40))
        self.rect = self.image.get_rect()

bolt_list=pygame.sprite.Group()
orb_list=pygame.sprite.Group()
allsprites=pygame.sprite.Group()


ship=Ship()
allsprites.add(ship)

for i in range (75):
    bolt=Bolt()
    bolt.rect.x=random.randrange(50,750)
    bolt.rect.y=random.randrange(50,850)
    bolt_list.add(bolt)

for i in range (15):
    orb=Orb()
    orb.rect.x=random.randrange(30,780)
    orb.rect.y=random.randrange(30,880)
    orb_list.add(orb)

WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)
BLACK = (0,0,0)

play = True
score = 0
clock = pygame.time.Clock()
start_time=time.time()
myFont= pygame.Font.SysFont("Arial",22)
text = myFont.render("Score= "+str(0),True, BLACK)

while play:
    clock.tick(60)
    for event in pygame.event.get:
        if event.type == pygame.QUIT():
            pygame.quit()
    
    timeSpent=time.time()-start_time
    if timeSpent >= 20:
        if score >= 15:
            screen.fill(BLACK)
            

