import pygame as pg
import math
from settings import *
import traceback

class RayCasting:
    def __init__(self, game):
        self.game = game
        self.ray_casting_result = []
        self.objects_to_render = []
        self.textures = self.game.object_renderer.wall_textures

    def get_objects_to_render(self):
        try:
            self.objects_to_render = []
            for ray, values in enumerate(self.ray_casting_result):
                depth, proj_height, texture, offset = values
                
                # Limite la hauteur maximale de projection pour éviter les problèmes de mémoire
                if proj_height > HEIGHT * 5:
                    proj_height = HEIGHT * 5
                
                # Convert offset to integer for subsurface (avec vérification)
                offset_x = int(offset * (TEXTURE_SIZE - SCALE))
                offset_x = max(0, min(offset_x, TEXTURE_SIZE - SCALE - 1))  # Limiter l'offset
                
                if proj_height < HEIGHT:
                    # Mur normal
                    try:
                        wall_column = self.textures[texture].subsurface(
                            offset_x, 0, SCALE, TEXTURE_SIZE
                        )
                        wall_column = pg.transform.scale(wall_column, (SCALE, int(proj_height)))
                    except Exception as e:
                        # Texture de fallback en cas d'erreur
                        wall_column = pg.Surface((SCALE, int(proj_height)))
                        wall_column.fill((128, 128, 128))  # Gris en fallback
                    
                    wall_pos = (ray * SCALE, HALF_HEIGHT - proj_height // 2)
                else:
                    # Mur très proche (occupe tout l'écran en hauteur)
                    try:
                        texture_height = min(TEXTURE_SIZE, TEXTURE_SIZE * HEIGHT / proj_height)
                        
                        # Éviter les valeurs négatives ou trop grandes
                        start_y = HALF_TEXTURE_SIZE - int(texture_height // 2)
                        start_y = max(0, min(start_y, TEXTURE_SIZE - 1))
                        
                        # Assurer texture_height valide
                        texture_height = min(texture_height, TEXTURE_SIZE - start_y)
                        
                        wall_column = self.textures[texture].subsurface(
                            offset_x, start_y, SCALE, int(texture_height)
                        )
                        wall_column = pg.transform.scale(wall_column, (SCALE, HEIGHT))
                    except Exception as e:
                        # Texture de fallback en cas d'erreur
                        wall_column = pg.Surface((SCALE, HEIGHT))
                        wall_column.fill((128, 128, 128))  # Gris en fallback
                        
                    wall_pos = (ray * SCALE, 0)
                
                self.objects_to_render.append((depth, wall_column, wall_pos))
        except Exception as e:
            self.game.error_logger.log_error(
                "Ray Casting Render Error", 
                str(e), 
                "RayCasting.get_objects_to_render", 
                traceback.format_exc()
            )

    def ray_cast(self):
        try:
            self.ray_casting_result = []
            texture_vert, texture_hor = 1, 1
            ox, oy = self.game.player.pos
            x_map, y_map = self.game.player.map_pos
            
            # Angles for casting rays
            ray_angle = self.game.player.angle - HALF_FOV + 0.0001
            
            for ray in range(NUM_RAYS):
                sin_a = math.sin(ray_angle)
                cos_a = math.cos(ray_angle)
                sin_a = 0.000001 if abs(sin_a) < 0.000001 else sin_a  # Éviter division par zéro
                cos_a = 0.000001 if abs(cos_a) < 0.000001 else cos_a
                
                # Horizontals
                y_hor, dy = (y_map + 1, 1) if sin_a > 0 else (y_map - 1e-6, -1)
                depth_hor = (y_hor - oy) / sin_a
                x_hor = ox + depth_hor * cos_a
                delta_depth = dy / sin_a
                dx = delta_depth * cos_a
                
                for i in range(MAX_DEPTH):
                    tile_hor = int(x_hor), int(y_hor)
                    if tile_hor in self.game.map.world_map:
                        texture_hor = self.game.map.world_map[tile_hor]
                        break
                    x_hor += dx
                    y_hor += dy
                    depth_hor += delta_depth
                
                # Verticals
                x_vert, dx = (x_map + 1, 1) if cos_a > 0 else (x_map - 1e-6, -1)
                depth_vert = (x_vert - ox) / cos_a
                y_vert = oy + depth_vert * sin_a
                delta_depth = dx / cos_a
                dy = delta_depth * sin_a
                
                for i in range(MAX_DEPTH):
                    tile_vert = int(x_vert), int(y_vert)
                    if tile_vert in self.game.map.world_map:
                        texture_vert = self.game.map.world_map[tile_vert]
                        break
                    x_vert += dx
                    y_vert += dy
                    depth_vert += delta_depth
                
                # Compare depths
                if depth_vert < depth_hor:
                    depth, texture = depth_vert, texture_vert
                    y_vert %= 1
                    offset = y_vert if cos_a > 0 else (1 - y_vert)
                else:
                    depth, texture = depth_hor, texture_hor
                    x_hor %= 1
                    offset = (1 - x_hor) if sin_a > 0 else x_hor
                
                # Remove fishbowl effect
                depth *= math.cos(self.game.player.angle - ray_angle)
                depth = max(0.00001, depth)  # Éviter les valeurs négatives ou nulles
                
                # Projection
                proj_height = min(int(SCREEN_DIST / depth), 15 * HEIGHT)  # Limiter la hauteur max
                
                # Ray casting result
                self.ray_casting_result.append((depth, proj_height, texture, offset))
                
                # Next ray
                ray_angle += DELTA_ANGLE
        except Exception as e:
            self.game.error_logger.log_error(
                "Ray Casting Error", str(e), "RayCasting.ray_cast", traceback.format_exc()
            )

    def ray_cast_player_npc(self):
        """Vérifie si le joueur est visible par l'ennemi à l'aide du ray casting"""
        if self.game.player.map_pos == self.map_pos:
            return True

        # Distance et angle vers le joueur
        px, py = self.game.player.pos
        dx, dy = px - self.x, py - self.y
        dist = math.sqrt(dx ** 2 + dy ** 2)

        # L'angle vers le joueur
        angle_to_player = math.atan2(dy, dx)

        # Nombre de rayons à tester
        rays_to_check = 3
        fov_check = math.pi / 4  # Champ de vision de vérification

        # Lancer des rayons pour vérifier si le joueur est visible
        for i in range(rays_to_check):
            # Calculer l'angle du rayon
            if rays_to_check > 1:
                ray_angle = angle_to_player - fov_check/2 + fov_check * i / (rays_to_check - 1)
            else:
                ray_angle = angle_to_player
                
            # Variables pour le ray casting
            sin_a = math.sin(ray_angle)
            cos_a = math.cos(ray_angle)
            sin_a = 0.000001 if abs(sin_a) < 0.000001 else sin_a
            cos_a = 0.000001 if abs(cos_a) < 0.000001 else cos_a
            
            # Horizontals
            y_hor, dy = (int(self.y) + 1, 1) if sin_a > 0 else (int(self.y) - 1e-6, -1)
            depth_hor = (y_hor - self.y) / sin_a
            x_hor = self.x + depth_hor * cos_a
            delta_depth = dy / sin_a
            dx = delta_depth * cos_a
            
            for j in range(MAX_DEPTH):
                tile_hor = int(x_hor), int(y_hor)
                if tile_hor == self.game.player.map_pos:
                    return True
                if tile_hor in self.game.map.world_map:
                    break
                x_hor += dx
                y_hor += dy
                depth_hor += delta_depth
            
            # Verticals
            x_vert, dx = (int(self.x) + 1, 1) if cos_a > 0 else (int(self.x) - 1e-6, -1)
            depth_vert = (x_vert - self.x) / cos_a
            y_vert = self.y + depth_vert * sin_a
            delta_depth = dx / cos_a
            dy = delta_depth * sin_a
            
            for j in range(MAX_DEPTH):
                tile_vert = int(x_vert), int(y_vert)
                if tile_vert == self.game.player.map_pos:
                    return True
                if tile_vert in self.game.map.world_map:
                    break
                x_vert += dx
                y_vert += dy
                depth_vert += delta_depth
                
        return False

    def can_see_player(self):
        """Détermine si l'ennemi peut voir le joueur"""
        # Vérifier d'abord la distance
        player_x, player_y = self.game.player.pos
        dist_to_player = math.sqrt((self.x - player_x) ** 2 + (self.y - player_y) ** 2)
        
        # Si trop loin, ne pas vérifier plus
        if dist_to_player > NPC_ATTACK_DIST * 1.5:
            return False
            
        # Ensuite, vérifier si le joueur est dans le champ de vision
        return self.ray_cast_player_npc()


    def update(self):
        try:
            self.ray_cast()
            self.get_objects_to_render()
        except Exception as e:
            self.game.error_logger.log_error(
                "Ray Casting Update Error", str(e), "RayCasting.update", traceback.format_exc()
            )