import pygame
import os
from EnemyClass import Enemy
from ShipClass import Ship
from GameClass import Game
from BulletClass import Bullet

# Cargar background
current_dir = os.path.dirname(__file__)
BACKGROUND = pygame.image.load(os.path.join('img', 'background.png'))

# Dimensiones
WIDTH, HEIGHT = 800, 600

class Drawing:
    def __init__(self, window):
        self.window = window
        self.font_hud = pygame.font.SysFont('comicsans', 30)
        self.font_points = pygame.font.SysFont('comicsans', 40)

    def drawing(self, game, player, enemies, FPS, puntos, nivel=1):
        # Dibujar fondo
        self.window.blit(BACKGROUND, (0, 0))

        # Dibujar enemigos
        for enemy in enemies[:]:
            enemy.draw(self.window)

        # Dibujar jugador
        player.draw(self.window)

        # Dibujar balas
        for bullet in player.fired_bullets:
            bullet.draw(self.window)

        # Dibujar HUD: puntaje, nivel y vidas
        points_label = self.font_points.render(f'Points: {puntos}', True, (255, 255, 255))
        level_label = self.font_hud.render(f'Level: {nivel}', True, (255, 255, 255))
        lives_label = self.font_hud.render(f'Lives: {game.lives}', True, (255, 255, 255))

        self.window.blit(points_label, (10, 10))
        self.window.blit(level_label, (WIDTH//2 - 50, 10))
        self.window.blit(lives_label, (WIDTH - 120, 10))

        # Actualizar pantalla
        pygame.display.update()
