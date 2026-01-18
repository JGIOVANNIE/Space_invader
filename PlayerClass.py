import pygame
import os
from ShipClass import Ship
from BulletClass import Bullet

import sys
import os

# Función para obtener la ruta correcta de un recurso (imagen, sonido) ya sea desde script o exe
def resource_path(relative_path):
    try:
        # PyInstaller crea un directorio temporal _MEIPASS
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Cargar imágenes
PLAYER_IMAGE = pygame.image.load(resource_path(os.path.join('img', 'player_image.png')))
BULLET_IMAGE = pygame.image.load(resource_path(os.path.join('img', 'bullet_image.png')))

class Player(Ship):
    def __init__(self, x, y, x_speed, y_speed, health=100):
        super().__init__(x, y, health)
        self.x_speed = x_speed
        self.y_speed = y_speed
        self.ship_img = PLAYER_IMAGE
        self.bullet_img = BULLET_IMAGE
        self.bullet_speed = -10
        self.max_health = health
        self.mask = pygame.mask.from_surface(self.ship_img)

        # Cooldowns y balas
        self.creation_cooldown_counter = 0
        self.bullet_cooldown_counter = 0
        self.cool_down = 20
        self.max_amount_bullets = 3
        self.bullets = []         # balas listas para disparar
        self.fired_bullets = []   # balas en pantalla

    def move(self, keys, screen_width, screen_height):
        # Movimiento vertical
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and self.y > 0:
            self.y -= self.y_speed
        elif (keys[pygame.K_DOWN] or keys[pygame.K_s]) and self.y < screen_height - self.ship_img.get_height() - 60:
            self.y += self.y_speed

        # Movimiento horizontal
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and self.x < screen_width - self.ship_img.get_width():
            self.x += self.x_speed
        elif (keys[pygame.K_LEFT] or keys[pygame.K_a]) and self.x > 0:
            self.x -= self.x_speed

    def create_bullets(self):
        if len(self.bullets) < self.max_amount_bullets and self.creation_cooldown_counter == 0:
            bullet = Bullet(
                x=self.x + (self.ship_img.get_width() - self.bullet_img.get_width()) / 2,
                y=self.y,
                img=self.bullet_img  # ahora coincide con Bullet.__init__
            )
            self.bullets.append(bullet)
            self.creation_cooldown_counter = 1


    def fire(self, window):
        """Dispara las balas y actualiza su posición en pantalla"""
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and self.bullets and self.bullet_cooldown_counter == 0:
            bullet = self.bullets.pop()
            bullet.x = self.x + (self.ship_img.get_width() - self.bullet_img.get_width()) / 2
            bullet.y = self.y
            self.fired_bullets.append(bullet)
            self.bullet_cooldown_counter = 1
            self.creation_cooldown_counter = 1

        for bullet in self.fired_bullets[:]:
            bullet.move(self.bullet_speed)
            bullet.draw(window)
            if bullet.y < -20:
                self.fired_bullets.remove(bullet)

    def hit(self, enemy):
        """
        Comprueba colisión de cada bala con un enemigo.
        Si alguna impacta, elimina la bala y devuelve True.
        """
        for bullet in self.fired_bullets[:]:
            bullet_mask = pygame.mask.from_surface(bullet.image)
            offset = (int(enemy.x - bullet.x), int(enemy.y - bullet.y))
            if enemy.mask.overlap(bullet_mask, offset):
                self.fired_bullets.remove(bullet)
                return True
        return False

    def cooldown(self):
        """Actualiza los contadores de cooldown"""
        if self.bullet_cooldown_counter > 0:
            self.bullet_cooldown_counter += 1
        if self.bullet_cooldown_counter >= self.cool_down:
            self.bullet_cooldown_counter = 0

        if self.creation_cooldown_counter > 0:
            self.creation_cooldown_counter += 1
        if self.creation_cooldown_counter >= self.cool_down:
            self.creation_cooldown_counter = 0

    def increase_speed(self, amount=0.5):
        """Aumenta la velocidad del jugador"""
        self.x_speed += amount
        self.y_speed += amount
