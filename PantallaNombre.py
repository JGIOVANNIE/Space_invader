import pygame
import os

class PantallaNombre:
    BLANCO = (255, 255, 255)
    NEGRO = (0, 0, 0)
    GRIS = (200, 200, 200)
    ANCHO = 800
    ALTO = 600

    def __init__(self, puntaje):
        self.puntaje = puntaje

        # Inicializar Pygame si no está
        if not pygame.get_init():
            pygame.init()

        # Usamos la ventana ya existente si existe
        self.ventana = pygame.display.get_surface()
        if self.ventana is None:
            self.ventana = pygame.display.set_mode((self.ANCHO, self.ALTO))
            pygame.display.set_caption("Ingresar nombre")

        # Fuentes
        self.fuente_titulo = pygame.font.Font(None, 30)
        self.fuente_subtitulo = pygame.font.Font(None, 36)
        self.fuente_input = pygame.font.Font(None, 36)

        # Input
        self.texto_input = ""
        self.input_active = False
        self.input_box = pygame.Rect(200, 200, 400, 50)
        self.boton_aceptar = pygame.Rect(300, 300, 200, 50)

        # Fondo
        self.fondo = self.cargar_imagen("menu_fondo.jpg")

    def ejecutar(self):
        run = True
        clock = pygame.time.Clock()
        while run:
            clock.tick(60)
            self.ventana.blit(self.fondo, (0, 0))

            # Texto
            titulo_texto = f"Felicidades! Tu puntaje: {self.puntaje}. Ingresa tu nombre"
            titulo_render = self.fuente_titulo.render(titulo_texto, True, self.BLANCO)
            self.ventana.blit(titulo_render, (self.ANCHO//2 - titulo_render.get_width()//2, 50))

            subtitulo_render = self.fuente_subtitulo.render("Space Invaders Hybridge", True, self.BLANCO)
            self.ventana.blit(subtitulo_render, (self.ANCHO//2 - subtitulo_render.get_width()//2, 100))

            # Input box
            color_input = self.GRIS if not self.input_active else self.BLANCO
            pygame.draw.rect(self.ventana, color_input, self.input_box, 2)
            texto_superficie = self.fuente_input.render(self.texto_input, True, self.BLANCO)
            self.ventana.blit(texto_superficie, (self.input_box.x + 5, self.input_box.y + 5))

            # Botón
            pygame.draw.rect(self.ventana, self.GRIS, self.boton_aceptar)
            texto_boton = self.fuente_input.render("Aceptar", True, self.NEGRO)
            texto_boton_rect = texto_boton.get_rect(center=self.boton_aceptar.center)
            self.ventana.blit(texto_boton, texto_boton_rect)

            # Eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.input_box.collidepoint(event.pos):
                        self.input_active = True
                    elif self.boton_aceptar.collidepoint(event.pos):
                        run = False  # finaliza y devuelve el nombre
                    else:
                        self.input_active = False
                if event.type == pygame.KEYDOWN and self.input_active:
                    if event.key == pygame.K_RETURN:
                        run = False
                    elif event.key == pygame.K_BACKSPACE:
                        self.texto_input = self.texto_input[:-1]
                    else:
                        self.texto_input += event.unicode

            pygame.display.flip()

        return self.texto_input  # Devuelve el nombre ingresado

    def cargar_imagen(self, nombre_archivo):
        ruta = os.path.join("img", nombre_archivo)
        img = pygame.image.load(ruta).convert()
        return pygame.transform.scale(img, (self.ANCHO, self.ALTO))
