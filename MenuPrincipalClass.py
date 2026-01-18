import pygame
import sys
import os
from pygame import mixer

# Inicializar Pygame
pygame.init()

class MenuPrincipal:
    # Colores
    BLANCO = (255, 255, 255)
    NEGRO = (0, 0, 0)
    ROJO = (255, 0, 0)

    # Tamaño de ventana
    ANCHO = 800
    ALTO = 600

    # Directorio de imágenes
    DIR_IMAGENES = "img"

    def __init__(self, init_game_mtd, init_score_mtd, init_about_mtd, ventana):
        self.init_game_mtd = init_game_mtd
        self.init_score_mtd = init_score_mtd
        self.init_about_mtd = init_about_mtd
        self.ventana = ventana

        # Música de fondo
        try:
            mixer.music.load('Space_invader/sounds/background_song.mp3')
            mixer.music.play(-1)
        except:
            print("No se pudo cargar el sonido")

    # Función para cargar imágenes
    def cargar_imagen(self, nombre_archivo):
        ruta = os.path.join(self.DIR_IMAGENES, nombre_archivo)
        return pygame.image.load(ruta).convert_alpha()

    # Función para mostrar texto y devolver el rectángulo
    def mostrar_texto(self, texto, font, color, superficie, x, y):
        texto_objeto = font.render(texto, True, color)
        rectangulo_texto = texto_objeto.get_rect(center=(x, y))
        superficie.blit(texto_objeto, rectangulo_texto)
        return rectangulo_texto

    # Menú principal
    def menu_principal(self):
        opciones = ["Iniciar juego", "Puntajes", "Acerca de", "Salir"]
        opcion_seleccionada = 0
        selector_rect = pygame.Rect(0, 0, 300, 50)

        # Cargar imágenes
        fondo = self.cargar_imagen("menu_fondo.jpg")
        fondo = pygame.transform.scale(fondo, (self.ANCHO, self.ALTO))
        logo = self.cargar_imagen("hybridge.gif")
        logo = pygame.transform.scale(logo, (80, 80))

        # Fuente
        font_titulo = pygame.font.Font(None, 64)
        font_subtitulo = pygame.font.Font(None, 36)
        font_opcion = pygame.font.Font(None, 32)

        while True:
            self.ventana.blit(fondo, (0, 0))
            self.mostrar_texto("Space Invaders", font_titulo, self.BLANCO, self.ventana, self.ANCHO // 2, self.ALTO // 4)
            self.mostrar_texto("Hybridge", font_subtitulo, self.BLANCO, self.ventana, self.ANCHO // 2, self.ALTO // 4 + 40)
            self.ventana.blit(logo, (self.ANCHO // 2 - 40, self.ALTO // 4 + 60))

            # Mostrar opciones
            rectangulos_texto = []
            espacio_vertical = 70  # Ajusta separación vertical
            inicio_y = self.ALTO // 4 + 160
            for i, opcion in enumerate(opciones):
                y = inicio_y + i * espacio_vertical
                rect_texto = self.mostrar_texto(opcion, font_opcion, self.BLANCO, self.ventana, self.ANCHO // 2, y)
                rectangulos_texto.append(rect_texto)

            # Dibujar selector
            selector_rect.centerx = self.ANCHO // 2
            selector_rect.centery = rectangulos_texto[opcion_seleccionada].centery
            pygame.draw.rect(self.ventana, self.ROJO, selector_rect, 2)

            pygame.display.update()

            # Eventos
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_UP:
                        opcion_seleccionada = (opcion_seleccionada - 1) % len(opciones)
                    elif evento.key == pygame.K_DOWN:
                        opcion_seleccionada = (opcion_seleccionada + 1) % len(opciones)
                    elif evento.key == pygame.K_RETURN:
                        opcion_elegida = opciones[opcion_seleccionada].lower()
                        if opcion_elegida == "iniciar juego":
                            self.init_game_mtd()
                        elif opcion_elegida == "puntajes":
                            self.init_score_mtd()
                        elif opcion_elegida == "acerca de":
                            self.init_about_mtd()
                        elif opcion_elegida == "salir":
                            pygame.quit()
                            sys.exit()
