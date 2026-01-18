import pygame
import sys
from assets import get_sound_path


# Inicializar pygame
pygame.init()


# Configurar la pantalla
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Ejemplo de Pygame Mixer")


# Cargar y reproducir música de fondo
pygame.mixer.music.load(get_sound_path("music.mp3"))
pygame.mixer.music.play(-1)  # Repetir indefinidamente


# Bucle principal del juego
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    # Lógica del juego


    # Dibujar en la pantalla
    screen.fill((255, 255, 255))
    pygame.display.flip()


# Salir del programa
pygame.quit()
sys.exit()