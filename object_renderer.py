import pygame as pg
from settings import *
import os
import traceback

class ObjectRenderer:
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.wall_textures = self.load_wall_textures()
        
        # Load sky image
        try:
            self.sky_image = self.get_texture('resources/textures/sky.png', (WIDTH, HALF_HEIGHT))
        except Exception as e:
            # Fallback sky texture
            self.sky_image = pg.Surface((WIDTH, HALF_HEIGHT))
            self.sky_image.fill((70, 130, 180))  # Sky blue
            
        self.sky_offset = 0
        
        # Create a surface for the floor
        self.floor_surface = pg.Surface((WIDTH, HALF_HEIGHT))
        self.floor_surface.fill((50, 50, 50))  # Dark gray floor
        
        # Water texture
        try:
            self.water_texture = self.get_texture('resources/textures/vague.png', (TEXTURE_SIZE, TEXTURE_SIZE))
        except Exception as e:
            # Fallback water texture
            self.water_texture = pg.Surface((TEXTURE_SIZE, TEXTURE_SIZE))
            self.water_texture.fill((65, 105, 225))  # Royal blue
            
        self.water_offset = 0
        
        # Blood screen
        try:
            self.blood_screen = self.get_texture('resources/textures/blood_screen.png', (WIDTH, HEIGHT))
        except Exception as e:
            # Fallback blood texture
            self.blood_screen = pg.Surface((WIDTH, HEIGHT), pg.SRCALPHA)
            pg.draw.rect(self.blood_screen, (200, 0, 0, 100), (0, 0, WIDTH, HEIGHT))
            
        # Create crosshair
        self.crosshair = self.create_crosshair()
        
        # Font for UI
        self.font = pg.font.Font(None, 36)
        
        # Game over and win screens
        try:
            self.game_over_image = self.get_texture('resources/textures/game_over.png', RES)
        except Exception as e:
            # Fallback game over screen
            self.game_over_image = self.create_text_screen("GAME OVER", (200, 0, 0))
            
        try:
            self.win_image = self.get_texture('resources/textures/win.png', RES)
        except Exception as e:
            # Fallback win screen
            self.win_image = self.create_text_screen("MISSION COMPLETE", (0, 200, 0))

    def create_text_screen(self, text, color):
        """Create a text screen as fallback for missing images"""
        surface = pg.Surface(RES)
        surface.fill((0, 0, 0))  # Black background
        
        font = pg.font.Font(None, 72)
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect(center=(HALF_WIDTH, HALF_HEIGHT))
        surface.blit(text_surface, text_rect)
        
        return surface

    def create_crosshair(self):
        """Create a small surface for the crosshair"""
        surface = pg.Surface((20, 20), pg.SRCALPHA)
        
        # Draw crosshair
        pg.draw.line(surface, 'white', (10, 0), (10, 20), 2)  # Vertical
        pg.draw.line(surface, 'white', (0, 10), (20, 10), 2)  # Horizontal
        
        return surface

    def draw(self):
        try:
            self.draw_background()
            self.render_walls()
            self.render_game_objects()
            self.draw_player_health()
            
            # Draw crosshair in center of screen
            crosshair_pos = (HALF_WIDTH - 10, HALF_HEIGHT - 10)
            self.screen.blit(self.crosshair, crosshair_pos)
            
            # Only draw blood screen if player is hurt
            if self.game.player.health < 70:
                self.player_damage()
            
            # Draw game over or win screen if needed
            self.game_over()
            self.win()
        except Exception as e:
            self.game.error_logger.log_error(
                "Draw Error", str(e), "ObjectRenderer.draw", traceback.format_exc()
            )

    def win(self):
        if self.game.player.win:
            self.screen.blit(self.win_image, (0, 0))

    def game_over(self):
        if self.game.player.health < 1:
            self.screen.blit(self.game_over_image, (0, 0))

    def player_damage(self):
        try:
            # Blood effect
            if self.game.player.health_recovery_delay > 0:
                alpha = min(self.game.player.health_recovery_delay, 100)
                self.blood_screen.set_alpha(alpha)
                self.screen.blit(self.blood_screen, (0, 0))
        except Exception as e:
            self.game.error_logger.log_error(
                "Player Damage Screen Error", 
                str(e), 
                "ObjectRenderer.player_damage", 
                traceback.format_exc()
            )

    def draw_player_health(self):
        # Draw player health
        health_text = f'Health: {self.game.player.health}'
        health_surface = self.font.render(health_text, True, 'white')
        self.screen.blit(health_surface, (20, 20))
        
        # Health bar
        health_width = int((self.game.player.health / PLAYER_MAX_HEALTH) * 200)
        pg.draw.rect(self.screen, 'red', (20, 50, health_width, 10))
        pg.draw.rect(self.screen, 'white', (20, 50, 200, 10), 1)

    def draw_weapon_ammo(self):
        if hasattr(self.game.weapon, 'current_ammo'):
            ammo_text = f'Ammo: {self.game.weapon.current_ammo}/{self.game.weapon.max_ammo}'
            ammo_surface = self.font.render(ammo_text, True, 'white')
            self.screen.blit(ammo_surface, (WIDTH - 200, 20))
            
            # Ammo bar
            ammo_width = int((self.game.weapon.current_ammo / self.game.weapon.max_ammo) * 200)
            pg.draw.rect(self.screen, 'yellow', (WIDTH - 220, HEIGHT - 40, ammo_width, 15))
            pg.draw.rect(self.screen, 'white', (WIDTH - 220, HEIGHT - 40, 200, 15), 2)

    def draw_background(self):
        # Sky with parallax scrolling based on player rotation
        self.sky_offset = (self.sky_offset + 4.5 * self.game.player.rel) % WIDTH
        self.screen.blit(self.sky_image, (-self.sky_offset, 0))
        self.screen.blit(self.sky_image, (-self.sky_offset + WIDTH, 0))
        
        # Draw floor
        self.screen.blit(self.floor_surface, (0, HALF_HEIGHT))

    def render_walls(self):
        for depth, image, pos in self.game.raycasting.objects_to_render:
            self.screen.blit(image, pos)

    def render_game_objects(self):
        try:
            # Create list of objects to render
            objects_to_render = []
            
            # Add sprites
            for sprite in self.game.object_handler.sprite_list:
                if sprite.norm_dist > 0.5:  # Don't render if too close
                    objects_to_render.append(
                        (sprite.norm_dist, sprite.image, (sprite.screen_x - sprite.sprite_half_width, 
                                                          HALF_HEIGHT - sprite.norm_dist * SCALE // 2))
                    )
            
            # Add NPCs
            for npc in self.game.object_handler.npc_list:
                if hasattr(npc, 'norm_dist') and npc.norm_dist > 0.5:  # Don't render if too close
                    objects_to_render.append(
                        (npc.norm_dist, npc.image, (npc.screen_x - npc.sprite_half_width, 
                                                    HALF_HEIGHT - npc.norm_dist * SCALE // 2))
                    )
            
            # Sort objects by distance and render
            if objects_to_render:
                objects_to_render.sort(key=lambda t: t[0], reverse=True)
                for _, image, pos in objects_to_render:
                    self.screen.blit(image, pos)
        except Exception as e:
            self.game.error_logger.log_error(
                "Rendering Game Objects Error", 
                str(e), 
                "ObjectRenderer.render_game_objects", 
                traceback.format_exc()
            )

    @staticmethod
    def get_texture(path, res=(TEXTURE_SIZE, TEXTURE_SIZE)):
        try:
            texture = pg.image.load(path).convert_alpha()
            return pg.transform.scale(texture, res)
        except Exception as e:
            print(f"Error loading texture {path}: {e}")
            # Create a simple checkered pattern as fallback
            fallback = pg.Surface(res)
            color1, color2 = (128, 128, 128), (64, 64, 64)  # Gray checkers
            checker_size = 16

    def load_wall_textures(self):
        return {
            1: self.get_texture('resources/textures/1.png'),
            2: self.get_texture('resources/textures/2.png'),
            3: self.get_texture('resources/textures/3.png'),
            4: self.get_texture('resources/textures/4.png'),
            5: self.get_texture('resources/textures/base.png'),
            # Add any other wall textures you're using
        }