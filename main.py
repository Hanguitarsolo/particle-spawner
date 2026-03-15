import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, MAX_PARTICLES
from particles import Particle, Explode
from random import choice, randint, uniform


display_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

particleGroup = pygame.sprite.Group()

def spawn_particle(n):
    n = min(n, MAX_PARTICLES - len(particleGroup))
    if n <= 0: 
        return
    for i in range(n):
        pos = pygame.mouse.get_pos()
        color = choice(("red", "green", "blue", "yellow", "white", "purple", "orange", "pink", "cyan", "magenta", "lime", "teal", "navy", "maroon", "olive", "silver", "gray", "black"))
        dir = pygame.math.Vector2(uniform(-1, 1), uniform(-1, 1))
        speed = randint(2, 5)
        Particle(particleGroup, pos, color, dir, speed)
        
def spawn_explodingparticle(n):
    n = min(n, MAX_PARTICLES - len(particleGroup))
    if n <= 0: 
        return
    for i in range(n):
        pos = pygame.mouse.get_pos()
        color = choice(("red", "green", "blue", "yellow", "white", "purple", "orange", "pink", "cyan", "magenta", "lime", "teal", "navy", "maroon", "olive", "silver", "gray", "black"))
        dir = pygame.math.Vector2(uniform(-2, 1.4), uniform(-0.5, 2))
        speed = randint(3, 8)
        Explode(particleGroup, pos, color, dir, speed)

def main_loop():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.MOUSEBUTTONDOWN:
                if pygame.mouse.get_pressed()[2]:
                    spawn_particle(1000)
                elif pygame.mouse.get_pressed()[0]:
                    spawn_explodingparticle(2000)
                    

        display_surface.fill((0, 0, 0)) 
        particleGroup.update()
        particleGroup.draw(display_surface)
        pygame.display.update()
        clock.tick(FPS)
        
if __name__ == "__main__":
    pygame.init()
    main_loop()
