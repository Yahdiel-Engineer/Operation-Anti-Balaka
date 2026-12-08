from settings import *
import pygame as pg
import math
import traceback

class Player:
    def __init__(self, game):
        self.game = game
        self.x, self.y = PLAYER_POS
        self.angle = PLAYER_ANGLE
        self.health = PLAYER_MAX_HEALTH
        self.rel = 0
        self.shot = False
        self.health_recovery_delay = 700
        self.health_recovery_time = pg.time.get_ticks()
        
        # Movement settings
        self.speed = PLAYER_SPEED
        self.rot_speed = PLAYER_ROT_SPEED
        self.diag_move_corr = 1 / math.sqrt(2)
        self.win = False
        
        # Log initial player state
        self.game.error_logger.log_player_state(self)

    def take_damage(self, damage):
        try:
            if self.health > 0:
                self.health -= damage
                self.health = max(0, self.health)  # Ensure health doesn't go below 0
                self.health_recovery_delay = PLAYER_HEALTH_RECOVERY_DELAY
                self.game.object_renderer.player_damage()
                self.game.sound.player_pain.play()
                
                if self.health <= 0:
                    self.check_game_over()
        except Exception as e:
            self.game.error_logger.log_error(
                "Player Damage Error", str(e), "Player.take_damage", traceback.format_exc()
            )

    def recover_health(self):
        try:
            if self.health <= 0:  # Don't recover if dead
                return
                
            current_time = pg.time.get_ticks()
            if (self.health < PLAYER_MAX_HEALTH and 
                current_time - self.health_recovery_time > self.health_recovery_delay):
                self.health += 1
                self.health_recovery_time = current_time
        except Exception as e:
            self.game.error_logger.log_error(
                "Health Recovery Error", 
                str(e), 
                "Player.recover_health",
                {
                    'health': self.health,
                    'max_health': PLAYER_MAX_HEALTH,
                    'current_time': pg.time.get_ticks(),
                    'recovery_delay': self.health_recovery_delay,
                    'last_recovery_time': getattr(self, 'health_recovery_time', 'Not Set')
                }
            )

    def check_health_recovery_delay(self):
        time_now = pg.time.get_ticks()
        if time_now - self.health_recovery_time > self.health_recovery_delay:
            return True
        return False

    def check_game_over(self):
        if self.health <= 0:
            self.game.object_renderer.game_over()
            pg.display.flip()
            pg.time.delay(1500)
            self.game.new_game()

    def get_damage(self, damage):
        self.take_damage(damage)

    def single_fire_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click (fire)
                self.shot = True
                if hasattr(self.game.weapon, 'shot'):
                    self.game.weapon.shot = True
            elif event.button == 3 and not self.game.weapon.reloading:  # Right click
                self.game.weapon.reload()

    def check_wall(self, x, y):
        # Super simple wall check
        return (int(x), int(y)) not in self.game.map.world_map

    def movement(self):
        try:
            # Get pressed keys
            keys = pg.key.get_pressed()
            
            # Calculate movement based on angle
            sin_a = math.sin(self.angle)
            cos_a = math.cos(self.angle)
            
            # Base movement speed with delta time
            speed = self.speed * self.game.delta_time
            
            # Initialize movement vectors
            dx, dy = 0, 0
            
            # Forward/Backward
            if keys[pg.K_w]:
                dx += cos_a * speed
                dy += sin_a * speed
            if keys[pg.K_s]:
                dx += -cos_a * speed
                dy += -sin_a * speed
            
            # Strafe Left/Right
            if keys[pg.K_a]:
                dx += sin_a * speed
                dy += -cos_a * speed
            if keys[pg.K_d]:
                dx += -sin_a * speed
                dy += cos_a * speed
            
            # Apply diagonal movement correction
            if dx != 0 and dy != 0:
                dx *= self.diag_move_corr
                dy *= self.diag_move_corr
            
            # Check collisions for X and Y separately to allow sliding along walls
            if self.check_wall(self.x + dx, self.y):
                self.x += dx
            if self.check_wall(self.x, self.y + dy):
                self.y += dy
        except Exception as e:
            self.game.error_logger.log_error(
                "Movement Error", str(e), "Player.movement", traceback.format_exc()
            )
            print(f"Error in player movement: {e}")

    def draw(self):
        # Only draw in debug mode
        if self.game.debug:
            pg.draw.circle(
                self.game.screen, 
                'green', 
                (int(self.x * 100 * MINIMAP_SCALE), 
                 int(self.y * 100 * MINIMAP_SCALE)), 
                5
            )
            # Draw player direction
            pg.draw.line(
                self.game.screen,
                'yellow',
                (int(self.x * 100 * MINIMAP_SCALE), int(self.y * 100 * MINIMAP_SCALE)),
                (int(self.x * 100 * MINIMAP_SCALE + 20 * math.cos(self.angle)),
                 int(self.y * 100 * MINIMAP_SCALE + 20 * math.sin(self.angle))),
                2
            )

    def mouse_control(self):
        try:
            mx, my = pg.mouse.get_pos()
            
            # Reset mouse position if it's near the screen edge
            if mx < MOUSE_BORDER_LEFT or mx > MOUSE_BORDER_RIGHT:
                pg.mouse.set_pos([HALF_WIDTH, HALF_HEIGHT])
            
            # Get mouse movement and limit max speed
            self.rel = pg.mouse.get_rel()[0]
            self.rel = max(-MOUSE_MAX_REL, min(MOUSE_MAX_REL, self.rel))
            
            # Update player angle based on mouse movement
            self.angle += self.rel * MOUSE_SENSITIVITY * self.game.delta_time
        except Exception as e:
            self.game.error_logger.log_error(
                "Mouse Control Error", str(e), "Player.mouse_control", traceback.format_exc()
            )

    def update(self):
        try:
            self.movement()
            self.mouse_control()
            self.recover_health()
            
            # Log player state if health is low
            if self.health < PLAYER_MAX_HEALTH * 0.5:
                self.game.error_logger.log_player_state(self)
        except Exception as e:
            self.game.error_logger.log_error(
                "Player Update Error", str(e), "Player.update", traceback.format_exc()
            )

    @property
    def pos(self):
        return self.x, self.y

    @property
    def map_pos(self):
        return int(self.x), int(self.y)
