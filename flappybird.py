import pygame
import random

pygame.init()


WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ПОТУЖНОЛЕТ")
clock = pygame.time.Clock()
FPS = 60


class Bird:
    def __init__(self):
        self.image = pygame.image.load("ptashka.png")
        self.image = pygame.transform.scale(self.image, (40,30))
        self.x = 200
        self.y = HEIGHT//2
        self.vel = 0
        self.gravity = 0.5
        self.jump_strength = -10
        self.rect = self.image.get_rect(topleft=(self.x, self.y))

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.vel = self.jump_strength
        self.vel += self.gravity
        self.y += self.vel
       
        if self.y < 0: self.y=0; self.vel=0
        if self.y > HEIGHT-30: self.y=HEIGHT-30; self.vel=0
        self.rect.topleft = (self.x, self.y)

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))


class Pipe:
    def __init__(self, x, y, top=False):
        self.image = pygame.image.load("pipe2.png" if top else "pipe.png")
        self.image = pygame.transform.scale(self.image, (70,400))
        self.top = top
        if top:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect = self.image.get_rect(midbottom=(x, y))
        else:
            self.rect = self.image.get_rect(midtop=(x, y))
        self.x = x
        self.y = y

    def update(self):
        self.x -= 5
        if self.top:
            self.rect.midbottom = (self.x, self.y)
        else:
            self.rect.midtop = (self.x, self.y)

    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)


bird = Bird()
pipes = []
pipe_timer = 0


running = True
while running:
    dt = clock.tick(FPS)
    pipe_timer += dt

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    if pipe_timer > 1600:
        pipe_timer = 0
        h = random.randint(200,600)
        gap = 200
        pipes.append(Pipe(WIDTH, h - gap//2, top=True))
        pipes.append(Pipe(WIDTH, h + gap//2, top=False))

    
    bird.update()
    for p in pipes:
        p.update()
    pipes = [p for p in pipes if p.x+70>0]

    
    for p in pipes:
        if bird.rect.colliderect(p.rect):
            print("Game Over!")
            running = False

    
    screen.fill((135,206,235))
    bird.draw(screen)
    for p in pipes:
        p.draw(screen)
    pygame.display.flip()

pygame.quit()