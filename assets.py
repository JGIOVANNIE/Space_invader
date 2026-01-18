"""Helpers para rutas y carga de recursos (imágenes) del juego.

Coloca aquí las rutas comunes y funciones para cargar imágenes usando
`os.path.join(BASE_DIR, "img", <nombre>)` y `pygame.image.load`.
"""
import os
import pygame

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE_DIR, "img")


def get_image_path(name: str) -> str:
    """Devuelve la ruta completa a la imagen con nombre `name` en img/"""
    return os.path.join(IMG_DIR, name)


def load_image(name: str) -> "pygame.Surface | None":
    """Carga y devuelve la imagen si existe, o None si hubo un error."""
    path = get_image_path(name)
    try:
        return pygame.image.load(path)
    except Exception:
        return None


# Sonidos
SOUND_DIR = os.path.join(BASE_DIR, "sounds")


def get_sound_path(name: str) -> str:
    """Devuelve la ruta completa al recurso de sonido en sounds/"""
    return os.path.join(SOUND_DIR, name)


def load_sound(name: str) -> "pygame.mixer.Sound | None":
    """Carga y devuelve un objeto Sound si existe, o None si hubo un error."""
    path = get_sound_path(name)
    try:
        return pygame.mixer.Sound(path)
    except Exception:
        return None
