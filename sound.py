import pygame as pg


class Sound:
    def __init__(self, game):
        self.game = game
        pg.mixer.init()
        self.path = 'resources/sound/'
        self.shotgun = pg.mixer.Sound(self.path + 'shotgun.wav')
        
        # Try to load reload sound, if not available, use shotgun sound
        try:
            self.reload = pg.mixer.Sound(self.path + 'reload.wav')
        except FileNotFoundError:
            print("Reload sound not found, using default sound")
            self.reload = self.shotgun  # Use shotgun sound as fallback
        self.npc_pain = pg.mixer.Sound(self.path + 'npc_pain.wav')
        self.npc_death = pg.mixer.Sound(self.path + 'npc_death.wav')
        self.npc_attack = pg.mixer.Sound(self.path + 'npc_attack.wav')
        self.npc_shot = pg.mixer.Sound(self.path + 'shotgun.wav')
        self.npc_attack.set_volume(0.2)
        self.player_pain = pg.mixer.Sound(self.path + 'player_pain.wav')
        # self.theme = pg.mixer.music.load(self.path + 'theme.mp3')
        pg.mixer.music.set_volume(0.3)