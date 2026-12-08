import pygame as pg
import sys
from settings import *
from map import *
from player import *
from raycasting import *
from object_renderer import *
from sprite_object import *
from object_handler import *
from weapon import *
from sound import *
from pathfinding import *
from menu import *
from error_logger import ErrorLogger
import traceback

class Game:
    def __init__(self):
        pg.init()
        pg.mouse.set_visible(False)
        self.screen = pg.display.set_mode(RES)
        pg.event.set_grab(True)
        self.clock = pg.time.Clock()
        self.delta_time = 1
        self.global_trigger = False
        self.global_event = pg.USEREVENT + 0
        pg.time.set_timer(self.global_event, 40)
        self.error_logger = ErrorLogger()
        self.debug = False  # Ajout d'un mode debug
        self.new_game()
        self.error_logger.log_game_state(self)

    def new_game(self):
        try:
            self.map = Map(self)
            self.player = Player(self)
            self.object_renderer = ObjectRenderer(self)
            self.raycasting = RayCasting(self)
            self.object_handler = ObjectHandler(self)
            self.weapon = Weapon(self)
            self.sound = Sound(self)
            self.pathfinding = PathFinding(self)
            self.menu = Menu(self)
        except Exception as e:
            self.error_logger.log_error(
                "Game Initialization Error", str(e), "Game.new_game", traceback.format_exc()
            )
            print(f"Error initializing new game: {e}")
            raise

    def new_mission(self, mission_number):
        """Handle mission changes"""
        try:
            # Clear existing objects if hasattr(self, 'object_handler'):
            if hasattr(self, 'object_handler'):
                self.object_handler.npc_list.clear()
                self.object_handler.npc_positions.clear()
            
            # Load new map
            success = self.map.load_mission(mission_number)
            if not success:
                self.error_logger.log_error(
                    "Mission Load Error", 
                    f"Failed to load mission {mission_number}", 
                    "Game.new_mission"
                )
                return False
                
            # Reset player stats if needed
            if hasattr(self, 'player'):
                self.player.health = PLAYER_MAX_HEALTH
                self.player.rel = 0
                self.player.health_recovery_delay = 700
                self.player.x, self.player.y = MAPS[mission_number]['start_pos']
                self.player.angle = MAPS[mission_number]['start_angle']
                self.player.win = False
            
            # Reinitialize object handler for new map
            self.object_handler = ObjectHandler(self)
            
            # Reset menu state
            self.menu.menu_active = False
            pg.mouse.set_visible(False)
            pg.event.set_grab(True)
            
            return True
        except Exception as e:
            self.error_logger.log_error(
                "Mission Change Error", str(e), "Game.new_mission", traceback.format_exc()
            )
            print(f"Error loading mission: {e}")
            return False

    def update(self):
        try:
            if not self.menu.menu_active:
                self.player.update()
                self.raycasting.update()
                self.object_handler.update()
                self.weapon.update()
            else:
                self.menu.update()
                
            pg.display.flip()
            self.delta_time = self.clock.tick(FPS)
            pg.display.set_caption(f'{self.clock.get_fps() :.1f}')
            
            if self.clock.get_fps() < 30:  # Log if performance is low
                self.error_logger.log_game_state(self)
        except Exception as e:
            self.error_logger.log_error(
                "Update Error", str(e), "Game.update", traceback.format_exc()
            )
            print(f"Error in update loop: {e}")

    def draw(self):
        try:
            if self.menu.menu_active:
                self.menu.draw()
            else:
                self.object_renderer.draw()
                self.weapon.draw()
                
                # Draw minimap if in debug mode
                if self.debug:
                    self.map.draw()
                    self.player.draw()
        except Exception as e:
            self.error_logger.log_error(
                "Draw Error", str(e), "Game.draw", traceback.format_exc()
            )
            print(f"Error drawing game elements: {e}")

    def check_events(self):
        self.global_trigger = False
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.quit_game()
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    self.menu.toggle()
                elif event.key == pg.K_F3:  # Toggle debug mode with F3
                    self.debug = not self.debug
            elif event.type == self.global_event:
                self.global_trigger = True
                
            if not self.menu.menu_active:
                self.player.single_fire_event(event)
            else:
                self.menu.handle_input(event)

    def quit_game(self):
        pg.quit()
        sys.exit()

    def run(self):
        while True:
            self.check_events()
            self.update()
            self.draw()


if __name__ == '__main__':
    try:
        game = Game()
        game.run()
    except Exception as e:
        # Log uncaught exceptions
        error_logger = ErrorLogger()
        error_logger.log_error(
            "Uncaught Exception", str(e), "main", traceback.format_exc()
        )
        pg.quit()
        raise e
