from sprite_object import *
from npc import *
import random
import traceback

class ObjectHandler:
    def __init__(self, game):
        try:
            self.game = game
            self.sprite_list = []
            self.npc_list = []
            self.npc_positions = {}
            
            # Number of enemies based on mission
            mission_enemies = {
                1: 3,  # Fewer enemies in first mission
                2: 4,
                3: 5
            }
            
            self.enemies = mission_enemies.get(game.map.current_mission, 3)
            self.spawn_npc()
            
        except Exception as e:
            game.error_logger.log_error(
                "Object Handler Initialization Error", 
                str(e), 
                "ObjectHandler.__init__", 
                traceback.format_exc()
            )
            # Set safe defaults
            self.sprite_list = []
            self.npc_list = []
            self.npc_positions = {}
            self.enemies = 0

    def spawn_npc(self):
        try:
            # Different positions for each mission
            mission_positions = {
                1: [
                    (3.5, 3.5), (5.5, 5.5), (7.5, 3.5),
                    (5.5, 7.5), (7.5, 7.5)
                ],
                2: [
                    (3.5, 3.5), (13.5, 3.5), (3.5, 6.5),
                    (6.5, 3.5), (10.5, 6.5), (13.5, 5.5)
                ],
                3: [
                    (5.5, 1.5), (11.5, 1.5), (5.5, 5.5),
                    (8.5, 5.5), (11.5, 5.5), (8.5, 7.5)
                ]
            }
            
            # Get positions for current mission
            positions = mission_positions.get(self.game.map.current_mission, [(5.5, 5.5)])
            
            # Spawn enemies
            for pos in positions[:self.enemies]:
                try:
                    # Check if position is valid (not in a wall)
                    if (int(pos[0]), int(pos[1])) not in self.game.map.world_map:
                        npc = SoldierNPC(self.game, pos=pos)
                        self.add_npc(npc)
                except Exception as e:
                    self.game.error_logger.log_error(
                        "NPC Spawn Error", 
                        str(e), 
                        "ObjectHandler.spawn_npc", 
                        traceback.format_exc()
                    )
            
        except Exception as e:
            self.game.error_logger.log_error(
                "NPC Spawn Error", 
                str(e), 
                "ObjectHandler.spawn_npc", 
                traceback.format_exc()
            )

    def update(self):
        try:
            # Update sprites
            for sprite in self.sprite_list:
                sprite.update()
                
            # Update NPCs
            for npc in self.npc_list:
                npc.update()
                
            # Track NPC positions
            self.npc_positions = {npc.map_pos for npc in self.npc_list if npc.alive}
            
            # Check if all NPCs are defeated for win condition
            if len([npc for npc in self.npc_list if npc.alive]) == 0 and len(self.npc_list) > 0:
                self.game.player.win = True
                
        except Exception as e:
            self.game.error_logger.log_error(
                "Object Update Error", 
                str(e), 
                "ObjectHandler.update", 
                traceback.format_exc()
            )

    def add_npc(self, npc):
        self.npc_list.append(npc)

    def add_sprite(self, sprite):
        self.sprite_list.append(sprite)
