import pygame

class Ship:
    def __init__(self, x, y, health=100):
        self.x = x
        self.y = y
        self.health = health

        self.ship_img = None
        self.bullet_img = None

        self.bullet_cooldown_counter = 0
        self.bullets = []
        self.fired_bullets = []
        self.cool_down = 120

    def draw(self, window):
        window.blit(self.ship_img, (self.x, self.y))

    def get_width(self):
        return self.ship_img.get_width()

    def get_height(self):
        return self.ship_img.get_height()

    def hit(self, obj):
        offset_x = int(obj.x - self.x)
        offset_y = int(obj.y - self.y)
        return self.mask.overlap(obj.mask, (offset_x, offset_y)) is not None

    def collision(self, other):
        offset_x = other.x - self.x
        offset_y = other.y - self.y
        return self.mask.overlap(other.mask, (offset_x, offset_y)) is not None