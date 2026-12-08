import os
import traceback
from datetime import datetime

class ErrorLogger:
    def __init__(self):
        # Create logs directory if it doesn't exist
        if not os.path.exists('game_logs'):
            os.makedirs('game_logs')
        
        # Create a new log file with today's date
        self.timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        self.log_file = f'game_logs/game_errors_{self.timestamp}.txt'
        
        with open(self.log_file, 'w', encoding='utf-8') as f:
            f.write('='*50 + '\n')
            f.write(f'Game Session Started at {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n')
            f.write('='*50 + '\n\n')

    def log_error(self, error_type, message, location="", attributes=None):
        """Log an error with full details"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(f'\nERROR REPORT - {timestamp}\n')
            f.write('='*30 + '\n')
            f.write(f'Error Type: {error_type}\n')
            if location:
                f.write(f'Location: {location}\n')
            f.write(f'Message: {message}\n')
            
            if attributes and isinstance(attributes, dict):
                f.write('\nAdditional Information:\n')
                for key, value in attributes.items():
                    f.write(f'  {key}: {value}\n')
            
            f.write('-'*50 + '\n')

    def log_player_state(self, player):
        """Log player state information"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(f'\nPLAYER STATE - {timestamp}\n')
            f.write('-'*30 + '\n')
            f.write(f'Position: ({player.x:.2f}, {player.y:.2f})\n')
            f.write(f'Health: {player.health}\n')
            f.write(f'Angle: {player.angle:.2f}\n')
            
            # Log all health-related attributes
            health_attrs = {
                attr: getattr(player, attr)
                for attr in dir(player)
                if 'health' in attr.lower() and not callable(getattr(player, attr))
            }
            if health_attrs:
                f.write('\nHealth-related attributes:\n')
                for attr, value in health_attrs.items():
                    f.write(f'  {attr}: {value}\n')
            
            f.write('-'*30 + '\n')

    def log_npc_state(self, npc):
        """Log NPC state information"""
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(f'\nNPC State - {datetime.now().strftime("%H:%M:%S")}\n')
            f.write('-'*30 + '\n')
            f.write(f'NPC Type: {npc.__class__.__name__}\n')
            f.write(f'Position: ({npc.x}, {npc.y})\n')
            # Log all attributes of the NPC
            f.write('Attributes:\n')
            for attr in dir(npc):
                if not attr.startswith('__'):
                    try:
                        value = getattr(npc, attr)
                        if not callable(value):
                            f.write(f'  {attr}: {value}\n')
                    except:
                        f.write(f'  {attr}: <error reading attribute>\n')
            f.write('-'*30 + '\n')

    def log_game_state(self, game_instance):
        """Log general game state"""
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(f'\nGame State - {datetime.now().strftime("%H:%M:%S")}\n')
            f.write('-'*30 + '\n')
            f.write(f'FPS: {game_instance.clock.get_fps():.1f}\n')
            f.write(f'Player Position: ({game_instance.player.x:.2f}, {game_instance.player.y:.2f})\n')
            f.write(f'Current Map: {game_instance.map.current_mission}\n')
            f.write(f'Active NPCs: {len(game_instance.object_handler.npc_list)}\n')
            f.write('-'*30 + '\n')
