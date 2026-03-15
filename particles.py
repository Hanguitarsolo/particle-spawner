import pygame
from random import randint
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS

class Particle(pygame.sprite.Sprite):
    def __init__(self, groups, pos, color, dir, speed):
        super().__init__(groups)
        self.pos=pos
        self.color=color
        self.dir=dir
        self.speed=speed
        self.alpha=255
        self.fadeRate=1.5
        self.size = 5
        self.t0=pygame.time.get_ticks()
        self.surf()
        self.exploding = False
        
    def surf(self):
        self.image = pygame.Surface((self.size, self.size)).convert_alpha()
        self.image.set_colorkey("black")
        pygame.draw.circle(self.image, self.color, (self.size/2, self.size/2), self.size/2)
        self.rect = self.image.get_rect(center=self.pos)
    
    def movement(self):
        self.pos+=self.dir*self.speed
        # self.speed*=0.97
        self.rect.center=self.pos
    
    def update(self):
        self.movement()
        self.colorChange()
        self.fade()
        self.checkPos()
        self.check()
        
    def check(self):
        t = pygame.time.get_ticks()
        if t - self.t0 > 250:
            self.kill()
        
    def colorChange(self):
        t = pygame.time.get_ticks()
        if t - self.t0 > 100:
            self.color = (randint(0,255), randint(0,255), randint(0,255))
            self.t0 = t
            self.surf()
    
    def checkPos(self):
        if (self.pos[0]<-50 or self.pos[0]>SCREEN_WIDTH+50) or (self.pos[1]<-50 or self.pos[1]>SCREEN_HEIGHT+50):
            self.kill()
        if (self.alpha<=0):
            self.kill()
    
    def fade(self):
        self.alpha-=self.fadeRate
        self.image.set_alpha(self.alpha)
        
class Explode(Particle):
    def __init__(self, groups, pos, color, dir, speed):        
        self.t0=pygame.time.get_ticks()
        self.lifetime = randint(250,600)
        self.exploding = False
        self.radius = 4
        self.max_radius = 25
        self.grow_rate = 12
        super().__init__(groups, pos, color, dir, speed)
        
    def timer(self):
        if not self.exploding:
            t=pygame.time.get_ticks()
            if t-self.t0>self.lifetime:
                self.exploding = True
    
    def inflate(self):
        self.size+=self.grow_rate
        self.surf()
        
    def update(self):
        self.movement()
        self.speed*=0.96
        self.timer()
        if self.exploding:
            self.inflate()
            self.fade()
        self.check()
        self.checkPos()
            
    def check(self):
        if self.size >= self.max_radius:
            self.kill() 
            
