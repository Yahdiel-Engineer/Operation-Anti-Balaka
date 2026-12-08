from sprite_object import AnimatedSprite
from settings import *
import pygame as pg
from collections import deque
import math
import os


class Weapon(AnimatedSprite):
    def __init__(self, game, path='resources/sprites/weapon/shotgun/0.png', scale=0.4, animation_time=90):
        super().__init__(game=game, path=path, scale=scale, animation_time=animation_time)
        self.images = deque()
        weapon_dir = 'resources/sprites/weapon/shotgun'  # Using existing shotgun directory for now
        for i in range(6):
            img_path = os.path.join(weapon_dir, f'{i}.png')
            img = pg.image.load(img_path).convert_alpha()
            img = pg.transform.smoothscale(img, (self.image.get_width() * scale, self.image.get_height() * scale))
            self.images.append(img)
        
        self.weapon_pos = (HALF_WIDTH - self.images[0].get_width() // 2, HEIGHT - self.images[0].get_height())
        self.reloading = False
        self.damage = 25
        self.max_ammo = 30
        self.current_ammo = self.max_ammo
        self.frame_counter = 0
        self.shot = False
        self.last_shot = pg.time.get_ticks()
        self.shot_delay = 100
        self.state = 0
        self.auto = True

    def update(self):
        self.check_animation_time()
        self.check_shot()
        self.animate()

    def check_shot(self):
        if pg.mouse.get_pressed()[0] and not self.reloading and self.current_ammo > 0:
            current_time = pg.time.get_ticks()
            if current_time - self.last_shot >= self.shot_delay:
                self.shot = True
                self.current_ammo -= 1
                self.last_shot = current_time
                self.game.player.shot = True
                if hasattr(self.game.sound, 'bizon'):
                    self.game.sound.bizon.play()
                else:
                    self.game.sound.shotgun.play()

    def reload(self):
        if not self.reloading and self.current_ammo < self.max_ammo:
            self.reloading = True
            self.state = 4
            if hasattr(self.game.sound, 'reload'):
                self.game.sound.reload.play()

    def animate(self):
        if self.reloading:
            if self.animation_trigger:
                if self.state == 4:
                    self.state = 5
                elif self.state == 5:
                    self.state = 0
                    self.reloading = False
                    self.current_ammo = self.max_ammo
        elif self.shot:
            if self.animation_trigger:
                if self.state < 3:
                    self.state += 1
                else:
                    self.state = 0
                    self.shot = False
                    self.game.player.shot = False
        elif self.state != 0:
            if self.animation_trigger:
                self.state = 0

    def draw(self):
        self.game.screen.blit(self.images[self.state], self.weapon_pos)
        
        # Draw ammo count with PP19 Bizon style
        ammo_text = f'PP19 BIZON: {self.current_ammo}/{self.max_ammo}'
        ammo_surface = pg.font.Font(None, 36).render(ammo_text, True, 'white')
        self.game.screen.blit(ammo_surface, (WIDTH - 250, HEIGHT - 50))