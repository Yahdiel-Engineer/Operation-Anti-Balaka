import pygame as pg
from map import MAPS
from settings import *
import traceback

class Menu:
    def __init__(self, game):
        try:
            self.game = game
            self.font = pg.font.Font(None, 72)
            self.font_small = pg.font.Font(None, 36)
            self.menu_active = True  # Start with menu active
            self.current_mission = 1
            self.total_missions = 3
            self.in_main_menu = True  # Track if we're in main menu
            
            # Main menu options
            self.main_options = ['Start Game', 'Mission Select', 'Controls', 'Quit']
            
            # Mission select options
            self.mission_options = ['Mission 1: Military Base', 
                                   'Mission 2: Bangui Streets', 
                                   'Mission 3: River Operation', 
                                   'Back to Main Menu']
            
            # Controls menu
            self.control_options = [
                'WASD: Move',
                'Mouse: Look around',
                'Left Click: Shoot',
                'Right Click: Reload',
                'ESC: Menu',
                'Back to Main Menu'
            ]
            
            self.selected_option = 0
            self.current_menu = self.main_options  # Track current menu being displayed
            self.background = pg.Surface(RES)
            
            # Create a semi-transparent dark background
            self.background.fill((0, 0, 0))
            self.background.set_alpha(200)
            
            # Load menu sounds if available
            try:
                self.select_sound = pg.mixer.Sound('resources/sound/menu_select.wav')
                self.confirm_sound = pg.mixer.Sound('resources/sound/menu_confirm.wav')
            except Exception:
                # Create silent sounds as fallback
                self.select_sound = pg.mixer.Sound(buffer=b'')
                self.confirm_sound = pg.mixer.Sound(buffer=b'')
                
        except Exception as e:
            print(f"Error initializing menu: {e}")
            self.game.error_logger.log_error(
                "Menu Initialization Error", 
                str(e), 
                "Menu.__init__", 
                traceback.format_exc()
            )

    def draw(self):
        try:
            if not self.menu_active:
                # Draw mission info during gameplay
                text = self.font_small.render(f'Mission {self.current_mission}: {MAPS[self.current_mission]["name"]}', 
                                             True, (255, 255, 255))
                self.game.screen.blit(text, (10, 10))
                
                hint = self.font_small.render('Press ESC for menu', True, (255, 255, 255))
                self.game.screen.blit(hint, (10, HEIGHT - 30))
                return
                
            # Draw semi-transparent background
            self.game.screen.blit(self.background, (0, 0))
            
            # Draw menu title
            if self.in_main_menu:
                title = self.font.render('Operation Anti-Balaka', True, (255, 0, 0))
            elif self.current_menu == self.mission_options:
                title = self.font.render('SELECT MISSION', True, (255, 0, 0))
            else:
                title = self.font.render('CONTROLS', True, (255, 0, 0))
                
            title_pos = title.get_rect(center=(WIDTH // 2, HEIGHT // 4))
            self.game.screen.blit(title, title_pos)
            
            # Draw menu options
            for i, option in enumerate(self.current_menu):
                color = (255, 255, 0) if i == self.selected_option else (255, 255, 255)
                text = self.font.render(option, True, color)
                pos = text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + i * 60))
                self.game.screen.blit(text, pos)
                
        except Exception as e:
            self.game.error_logger.log_error(
                "Menu Draw Error", 
                str(e), 
                "Menu.draw", 
                traceback.format_exc()
            )

    def handle_input(self, event):
        try:
            # Handle mouse clicks and key presses for menu options
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_UP and self.selected_option > 0:
                    self.selected_option -= 1
                    self.select_sound.play()
                elif event.key == pg.K_DOWN and self.selected_option < len(self.current_menu) - 1:
                    self.selected_option += 1
                    self.select_sound.play()
                elif event.key == pg.K_RETURN:
                    self.confirm_sound.play()
                    self.handle_selection()
                elif event.key == pg.K_ESCAPE and not self.in_main_menu:
                    self.current_menu = self.main_options
                    self.in_main_menu = True
                    self.selected_option = 0
                    self.select_sound.play()
        except Exception as e:
            self.game.error_logger.log_error(
                "Menu Input Error", 
                str(e), 
                "Menu.handle_input", 
                traceback.format_exc()
            )

    def update(self):
        # Update menu state - animation or effects could go here
        pass

    def handle_selection(self):
        if self.in_main_menu:
            self.handle_main_menu()
        elif self.current_menu == self.mission_options:
            self.handle_mission_select()
        elif self.current_menu == self.control_options:
            self.handle_controls()

    def handle_main_menu(self):
        try:
            if self.main_options[self.selected_option] == 'Start Game':
                self.start_game(1)  # Start with first mission
            elif self.main_options[self.selected_option] == 'Mission Select':
                self.current_menu = self.mission_options
                self.in_main_menu = False
                self.selected_option = 0
            elif self.main_options[self.selected_option] == 'Controls':
                self.current_menu = self.control_options
                self.in_main_menu = False
                self.selected_option = 0
            elif self.main_options[self.selected_option] == 'Quit':
                self.game.quit_game()
        except Exception as e:
            self.game.error_logger.log_error(
                "Menu Selection Error", 
                str(e), 
                "Menu.handle_main_menu", 
                traceback.format_exc()
            )

    def handle_mission_select(self):
        try:
            if self.selected_option == len(self.mission_options) - 1:  # Back option
                self.current_menu = self.main_options
                self.in_main_menu = True
                self.selected_option = 0
            else:
                self.start_game(self.selected_option + 1)
        except Exception as e:
            self.game.error_logger.log_error(
                "Mission Select Error", 
                str(e), 
                "Menu.handle_mission_select", 
                traceback.format_exc()
            )

    def handle_controls(self):
        try:
            if self.selected_option == len(self.control_options) - 1:  # Back option
                self.current_menu = self.main_options
                self.in_main_menu = True
                self.selected_option = 0
        except Exception as e:
            self.game.error_logger.log_error(
                "Controls Menu Error", 
                str(e), 
                "Menu.handle_controls", 
                traceback.format_exc()
            )

    def start_game(self, mission_number):
        """Start the game with the selected mission"""
        try:
            success = self.game.new_mission(mission_number)
            if success:
                self.current_mission = mission_number
                self.menu_active = False
                pg.mouse.set_visible(False)
                pg.event.set_grab(True)
        except Exception as e:
            self.game.error_logger.log_error(
                "Game Start Error", 
                str(e), 
                "Menu.start_game", 
                traceback.format_exc()
            )

    def toggle(self):
        """Toggle the menu visibility"""
        try:
            self.menu_active = not self.menu_active
            pg.mouse.set_visible(self.menu_active)
            pg.event.set_grab(not self.menu_active)
        except Exception as e:
            self.game.error_logger.log_error(
                "Menu Toggle Error", 
                str(e), 
                "Menu.toggle", 
                traceback.format_exc()
            )
