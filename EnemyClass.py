import pygame
import random
import os
from ShipClass import Ship

# Cargar imágenes
ENEMY_BLUE_IMAGE = pygame.image.load(os.path.join('img', 'enemy_blue_image.png'))
ENEMY_GREEN_IMAGE = pygame.image.load(os.path.join('img', 'enemy_green_image.png'))
ENEMY_PURPLE_IMAGE = pygame.image.load(os.path.join('img', 'enemy_purple_image.png'))

SHOT_BLUE_IMAGE = pygame.image.load(os.path.join('img', 'shot_blue.png'))
SHOT_GREEN_IMAGE = pygame.image.load(os.path.join('img', 'shot_green.png'))
SHOT_PURPLE_IMAGE = pygame.image.load(os.path.join('img', 'shot_purple.png'))

class Enemy(Ship):
    COLOR = {
        'blue': (ENEMY_BLUE_IMAGE, SHOT_BLUE_IMAGE),
        'green': (ENEMY_GREEN_IMAGE, SHOT_GREEN_IMAGE),
        'purple': (ENEMY_PURPLE_IMAGE, SHOT_PURPLE_IMAGE)
    }

    def __init__(self, speed, x=50, y=50, color='blue', health=100):
        super().__init__(x, y, health)
        self.ship_img, self.bullet_img = self.COLOR[color]
        self.mask = pygame.mask.from_surface(self.ship_img)
        self.speed = speed

    def move(self):
        self.y += self.speed

    @classmethod
    def create(self, amount, width, speed):
        enemies = []

        enemy_width = ENEMY_BLUE_IMAGE.get_width()
        
        for i in range(amount):
            enemy = Enemy(
                speed=speed,
                x=random.randrange(
                    20,
                    width - enemy_width - 20
                ),
                y=random.randrange(-1000, -100),
                color=random.choice(["blue", "green", "purple"])
            )
            enemies.append(enemy)

        return enemies

