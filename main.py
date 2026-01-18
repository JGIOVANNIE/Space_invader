import pygame
import os
from PlayerClass import Player
from EnemyClass import Enemy
from GameClass import Game
from DrawingClass import Drawing
from PantallaNombre import PantallaNombre
from MenuPrincipalClass import MenuPrincipal
from MenuPuntajeClass import MenuPuntajes
from AcercaDeMenuClass import MenuAcercaDe

# Inicialización
pygame.init()

# Ventana
WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders Hybridge")

# Cargar imágenes
PLAYER_IMAGE = pygame.image.load(os.path.join('img', 'player_image.png'))
BULLET_IMAGE = pygame.image.load(os.path.join('img', 'bullet_image.png'))
BACKGROUND = pygame.image.load(os.path.join('img', 'background.png'))

# Archivo de puntajes
SCORE_FILE = "puntajes.txt"

# Música
try:
    pygame.mixer.music.load('sounds/background_song.mp3')
    pygame.mixer.music.play(-1)
except:
    print("No se pudo cargar el sonido")

# ----------------- Funciones para menús -----------------
def start_game():
    """Ejecuta el juego y devuelve el puntaje final"""
    clock = pygame.time.Clock()
    FPS = 60
    puntos = 0
    nivel = 1

    # Instancia del jugador
    player_x = (WIDTH - PLAYER_IMAGE.get_width()) // 2
    player_y = HEIGHT - 120
    player = Player(x=player_x, y=player_y, x_speed=5, y_speed=4)

    # Enemigos
    enemy_wave = 4
    enemies = Enemy.create(amount=enemy_wave, width=WIDTH, speed=0.8)

    # Instancia de Game y Drawing
    font = pygame.font.SysFont('comicsans', 30)
    game = Game(font, FPS, lives=3, window=WIN, screen_width=WIDTH, screen_height=HEIGHT)
    draw = Drawing(WIN)

    run = True
    while run:
        clock.tick(FPS)
        WIN.blit(BACKGROUND, (0, 0))

        # Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        keys = pygame.key.get_pressed()
        player.move(keys, WIDTH, HEIGHT)
        player.create_bullets()
        player.cooldown()
        player.fire(WIN)

        # Mover enemigos y detectar colisiones
        for enemy in enemies[:]:
            enemy.move()

            # Colisión bala-enemigo
            if player.hit(enemy):
                enemies.remove(enemy)
                puntos += 10
                try:
                    crash_sound = pygame.mixer.Sound("sounds/explosion.wav")
                    crash_sound.play()
                except:
                    pass

            # Colisión enemigo-jugador
            if player.mask.overlap(enemy.mask, (int(enemy.x - player.x), int(enemy.y - player.y))):
                enemies.remove(enemy)
                game.lives -= 1
                try:
                    crash_sound = pygame.mixer.Sound("sounds/explosion.wav")
                    crash_sound.play()
                except:
                    pass

            # Enemigo llega al fondo
            if enemy.y + enemy.ship_img.get_height() >= HEIGHT:
                game.lives -= 1
                enemies.remove(enemy)

        # Nueva ola de enemigos
        if len(enemies) == 0:
            nivel += 1
            enemy_wave = int(enemy_wave * 1.15)  # aumenta 15%
            enemies = Enemy.create(amount=enemy_wave, width=WIDTH, speed=0.8 + 0.2*nivel)
            player.increase_speed(0.5)

        # Dibujar todo
        draw.drawing(game, player, enemies, FPS, puntos, nivel)
        pygame.display.update()

        if game.over() or game.lives <= 0:
            run = False

    # Pedir nombre al terminar el juego
    # Después de terminar el juego
    player_name = PantallaNombre(puntos).ejecutar()

    # Guardar puntaje
    with open(SCORE_FILE, "a") as f:
        f.write(f"{player_name},{puntos}\n")
    print(f"Se guardó el puntaje: {player_name},{puntos}")

    # Volver al menú principal
    main_menu()



def show_scores():
    MenuPuntajes(lambda: main_menu()).ejecutar()

def show_about():
    MenuAcercaDe(lambda: main_menu()).ejecutar()

def main_menu():
    # Mostrar menú principal
    menu = MenuPrincipal(
        start_game,
        show_scores,
        show_about,
        ventana=WIN
    )
    menu.menu_principal()



# ----------------- Ejecutar -----------------
if __name__ == "__main__":
    main_menu()
    pygame.quit()
