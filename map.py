import pygame as pg
from settings import *
import traceback

_ = False  # Define empty space

# Define different mission maps
MAPS = {
    1: {
        'name': 'Military Base',
        'map': [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, _, _, 5, 5, 5, _, _, _, _, 4, 4, 4, _, _, 1],
            [1, _, _, 5, 5, 5, _, _, _, _, _, _, 4, _, _, 1],
            [1, _, _, 5, 5, 5, _, _, _, _, _, _, 4, _, _, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ],
        'start_pos': (1.5, 5.0),
        'start_angle': 0
    },
    2: {
        'name': 'Bangui Streets',
        'map': [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, _, _, _, _, _, 2, 2, _, _, _, _, _, _, _, 1],
            [1, _, _, 2, 2, _, 2, 2, _, _, 2, 2, _, _, _, 1],
            [1, _, _, 2, 2, _, _, _, _, _, 2, 2, _, _, _, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ],
        'start_pos': (8.0, 5.0),
        'start_angle': 0
    },
    3: {
        'name': 'River Operation',
        'map': [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, _, _, _, 3, 3, 3, 3, 3, 3, 3, _, _, _, _, 1],
            [1, _, _, _, 3, _, _, _, _, _, 3, _, _, _, _, 1],
            [1, _, _, _, 3, _, _, _, _, _, 3, _, _, _, _, 1],
            [1, _, _, _, 3, 3, 3, 3, 3, 3, 3, _, _, _, _, 1],
            [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ],
        'start_pos': (1.5, 1.5),
        'start_angle': 0
    }
}

class Map:
    def __init__(self, game):
        try:
            self.game = game
            self.current_mission = 1
            self.mini_map = MAPS[1]['map']  # Start with first mission
            self.world_map = {}
            self.rows = len(self.mini_map)
            self.cols = len(self.mini_map[0]) if self.rows > 0 else 0
            self.grid = [row[:] for row in self.mini_map]  # Deep copy for grid
            self.get_map()
        except Exception as e:
            print(f"Error initializing map: {e}")
            self.game.error_logger.log_error(
                "Map Initialization Error", str(e), "Map.__init__", traceback.format_exc()
            )
            # Create safe fallback
            self.current_mission = 1
            self.mini_map = MAPS[1]['map']
            self.world_map = {}
            self.rows = len(self.mini_map)
            self.cols = len(self.mini_map[0])
            self.grid = [row[:] for row in self.mini_map]
            self.get_map()

    def load_mission(self, mission_number):
        """Load mission map data"""
        try:
            if mission_number in MAPS:
                self.current_mission = mission_number
                self.mini_map = MAPS[mission_number]['map']
                
                # Update dimensions and grid
                self.rows = len(self.mini_map)
                self.cols = len(self.mini_map[0]) if self.rows > 0 else 0
                self.grid = [row[:] for row in self.mini_map]  # Deep copy
                
                # Update world map
                self.get_map()
                return True
                
            return False
        except Exception as e:
            self.game.error_logger.log_error(
                "Mission Load Error", 
                str(e), 
                "Map.load_mission", 
                traceback.format_exc()
            )
            return False

    def get_map(self):
        try:
            self.world_map = {}
            for j, row in enumerate(self.mini_map):
                for i, value in enumerate(row):
                    if value:
                        self.world_map[(i, j)] = value
            
            # Update dimensions
            self.rows = len(self.mini_map)
            self.cols = len(self.mini_map[0]) if self.rows > 0 else 0
        except Exception as e:
            self.game.error_logger.log_error(
                "Map Generation Error", 
                str(e), 
                "Map.get_map", 
                traceback.format_exc()
            )

    def draw(self):
        # Only draw in debug mode
        if self.game.debug:
            # Draw minimap - filled tiles
            for pos, value in self.world_map.items():
                color = TERRAIN_COLORS.get(value, (200, 200, 200))  # Default to light gray
                pg.draw.rect(
                    self.game.screen, 
                    color,
                    (pos[0] * 100 * MINIMAP_SCALE, 
                     pos[1] * 100 * MINIMAP_SCALE, 
                     100 * MINIMAP_SCALE, 
                     100 * MINIMAP_SCALE)
                )
            
            # Draw grid overlay
            for j in range(self.rows):
                for i in range(self.cols):
                    pg.draw.rect(
                        self.game.screen, 
                        'darkgray', 
                        (i * 100 * MINIMAP_SCALE, 
                         j * 100 * MINIMAP_SCALE, 
                         100 * MINIMAP_SCALE, 
                         100 * MINIMAP_SCALE), 
                        1
                    )
