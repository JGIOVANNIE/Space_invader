import pygame

import pygame

class Bullet:
    def __init__(self, x, y, img):
        self.x = x
        self.y = y
        self.image = img
        self.mask = pygame.mask.from_surface(self.image)

    def move(self, speed):
        self.y += speed  # speed negativo = sube, positivo = baja

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

    
    def collision(self, obj):
        offset = (int(self.x - obj.x - 30), int(self.y - obj.y - 20))
        return self.mask.overlap(obj.mask, offset)
