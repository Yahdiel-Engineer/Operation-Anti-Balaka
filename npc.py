from sprite_object import *
import pygame as pg
import math
import random
import time
import traceback

class NPC(AnimatedSprite):
    def __init__(self, game, path='resources/sprites/npc/soldier/0.png', pos=(10.5, 5.5), scale=0.6, shift=0.38, animation_time=180):
        try:
            super().__init__(game, path, pos, scale, shift, animation_time)
            
            # Safely load image sets
            self.attack_images = self.get_images(self.path + '/attack')
            self.death_images = self.get_images(self.path + '/death')
            self.idle_images = self.get_images(self.path + '/idle')
            self.pain_images = self.get_images(self.path + '/pain')
            self.walk_images = self.get_images(self.path + '/walk')
            
            # Fallback - if any image set is empty, create a placeholder
            if not self.attack_images:
                self.create_placeholder_image(self.attack_images)
            if not self.death_images:
                self.create_placeholder_image(self.death_images)
            if not self.idle_images:
                self.create_placeholder_image(self.idle_images)
            if not self.pain_images:
                self.create_placeholder_image(self.pain_images)
            if not self.walk_images:
                self.create_placeholder_image(self.walk_images)
            
            # Stats
            self.health = 100
            self.alive = True
            self.pain = False
            self.speed = NPC_SPEED
            self.size = 10
            self.attack_damage = 10
            self.accuracy = 0.15
            self.attack_dist = NPC_ATTACK_DIST
            self.attack_cooldown = 1000  # milliseconds
            self.last_attack = 0
            
            # Position and movement
            self.x, self.y = pos
            self.initial_pos = pos
            self.move_delay = 3000  # Time between direction changes (ms)
            self.last_move_time = pg.time.get_ticks()
            self.move_direction = random.uniform(0, 2 * math.pi)
            
            # Calculate initial direction vectors
            self.dx = math.cos(self.move_direction) * self.speed
            self.dy = math.sin(self.move_direction) * self.speed
            
            # Ray casting
            self.ray_cast_value = False
            self.player_search_trigger = False
            
            # Animation state
            self.death_animation_complete = False
            self.death_frame_index = 0
            
        except Exception as e:
            game.error_logger.log_error(
                "NPC Initialization Error", 
                str(e), 
                "NPC.__init__", 
                traceback.format_exc()
            )
            # Set safe defaults
            self.health = 100
            self.alive = True
            self.speed = 0.02
            self.x, self.y = pos
            self.dx, self.dy = 0, 0
            self.death_animation_complete = False
            self.death_frame_index = 0

    def create_placeholder_image(self, image_list):
        """Create a colored placeholder image when sprite assets are missing"""
        placeholder = pg.Surface((64, 64))
        placeholder.fill((255, 0, 0))  # Red placeholder
        image_list.append(placeholder)

    def update(self):
        try:
            self.check_animation_time()
            
            if self.alive:
                self.ray_cast_value = True
                self.movement()
                
                # Choisir l'animation appropriée
                if self.pain:
                    self.animate(self.pain_images)
                    self.pain = False
                else:
                    self.animate(self.walk_images)
                
                self.check_hit()
                self.attack()
            else:
                # Si le NPC est mort, jouer l'animation de mort une seule fois
                if not self.death_animation_complete:
                    if self.animation_trigger:
                        if self.death_frame_index < len(self.death_images):
                            self.image = self.death_images[self.death_frame_index]
                            self.death_frame_index += 1
                        else:
                            self.death_animation_complete = True
                            self.image = self.death_images[-1]  # Garder la dernière image
            
            super().update()
        except Exception as e:
            self.game.error_logger.log_error(
                "NPC Update Error", 
                str(e), 
                "NPC.update", 
                traceback.format_exc()
            )

    def movement(self):
        try:
            # Calculer la distance au joueur
            player_x, player_y = self.game.player.pos
            dist_to_player = math.sqrt((self.x - player_x) ** 2 + (self.y - player_y) ** 2)
            
            # Décider si le NPC doit poursuivre ou fuir le joueur
            if dist_to_player < NPC_ATTACK_DIST and dist_to_player > 0.5:
                # L'ennemi voit le joueur et est à distance d'attaque - poursuivre
                
                # Calculer l'angle vers le joueur
                angle_to_player = math.atan2(player_y - self.y, player_x - self.x)
                
                # Calculer la direction avec une petite variation aléatoire pour le comportement plus naturel
                variation = random.uniform(-0.2, 0.2)
                self.move_direction = angle_to_player + variation
                
                # Vitesse de poursuite
                chase_speed = self.speed * 1.2  # Un peu plus rapide en poursuite
                
                # Calculer les composantes de déplacement
                self.dx = math.cos(self.move_direction) * chase_speed
                self.dy = math.sin(self.move_direction) * chase_speed
                
            elif dist_to_player < 0.5:
                # L'ennemi est trop proche du joueur - s'éloigner
                angle_to_player = math.atan2(player_y - self.y, player_x - self.x)
                
                # Direction opposée au joueur (fuite)
                self.move_direction = angle_to_player + math.pi
                
                # Vitesse de fuite
                retreat_speed = self.speed * 1.5
                
                # Calculer les composantes de déplacement
                self.dx = math.cos(self.move_direction) * retreat_speed
                self.dy = math.sin(self.move_direction) * retreat_speed
                
            else:
                # Comportement normal - mouvement aléatoire
                current_time = pg.time.get_ticks()
                if current_time - self.last_move_time > self.move_delay:
                    # Choisir une nouvelle direction aléatoire
                    self.move_direction = random.uniform(0, 2 * math.pi)
                    self.dx = math.cos(self.move_direction) * self.speed
                    self.dy = math.sin(self.move_direction) * self.speed
                    self.last_move_time = current_time
            
            # Appliquer le mouvement sans utiliser delta_time pour le mouvement de base
            # Cela rend le mouvement indépendant du framerate et de la vitesse du joueur
            next_x = self.x + self.dx
            if self.check_wall(int(next_x), int(self.y)):
                self.x = next_x
            else:
                # Collision avec un mur, inverser la composante de direction
                self.dx *= -1
                
            next_y = self.y + self.dy
            if self.check_wall(int(self.x), int(next_y)):
                self.y = next_y
            else:
                # Collision avec un mur, inverser la composante de direction
                self.dy *= -1
                
        except Exception as e:
            self.game.error_logger.log_error(
                "NPC Movement Error", 
                str(e), 
                "NPC.movement", 
                traceback.format_exc()
            )

    def check_wall(self, x, y):
        return (x, y) not in self.game.map.world_map

    def check_hit(self):
        """Check if the NPC was hit by a weapon"""
        if self.game.player.shot and self.ray_cast_value and self.dist < 3:
            # Calculate hit chance based on distance and accuracy
            if random.random() < self.accuracy:
                self.health -= self.game.weapon.damage
                self.pain = True
                
                # Play hit sound
                if hasattr(self.game.sound, 'npc_pain'):
                    self.game.sound.npc_pain.play()
                
                # Check if NPC died
                if self.health <= 0:
                    self.alive = False
                    if hasattr(self.game.sound, 'npc_death'):
                        self.game.sound.npc_death.play()
                else:
                    # Si le NPC n'est pas mort, il continue à bouger
                    self.pain = False

    def attack(self):
        """Gère le tir du NPC"""
        try:
            if not self.alive:
                return

            # Calculer la distance au joueur
            player_x, player_y = self.game.player.pos
            dist_to_player = math.sqrt((self.x - player_x) ** 2 + (self.y - player_y) ** 2)
            
            # Vérifier si le joueur est à portée et visible
            if dist_to_player < self.attack_dist and self.ray_cast_value:
                current_time = pg.time.get_ticks()
                if current_time - self.last_attack > self.attack_cooldown:
                    # Calculer la chance de toucher basée sur la distance et la précision
                    hit_chance = self.accuracy * (1 - (dist_to_player / self.attack_dist))
                    if random.random() < hit_chance:
                        # Infliger des dégâts au joueur
                        self.game.player.take_damage(self.attack_damage)
                        # Jouer le son de tir
                        if hasattr(self.game.sound, 'npc_attack'):
                            self.game.sound.npc_attack.play()
                    self.last_attack = current_time
        except Exception as e:
            self.game.error_logger.log_error(
                "NPC Attack Error", 
                str(e), 
                "NPC.attack", 
                traceback.format_exc()
            )

    @property
    def map_pos(self):
        return int(self.x), int(self.y)

class SoldierNPC(NPC):
    def __init__(self, game, path='resources/sprites/npc/soldier/0.png', pos=(10.5, 5.5), scale=0.6, shift=0.38, animation_time=180):
        super().__init__(game, path, pos, scale, shift, animation_time)
        # Additional soldier-specific properties could go here
        
        # Increase soldier's attack damage
        self.attack_damage = 15
        
        # Improve accuracy 
        self.accuracy = 0.2

