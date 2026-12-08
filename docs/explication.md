# Explication du Code - Operation Anti-Balaka

## Introduction
Ce document détaille le code du projet Operation Anti-Balaka, un jeu de tir à la première personne développé en Python avec Pygame. Chaque section explique une partie spécifique du code et sa fonctionnalité.

## Structure du Projet

### main.py
- **Fonction**: Point d'entrée du jeu.
- **Description**: Initialise la classe `Game`, qui gère la boucle principale du jeu, les événements, et les mises à jour de l'état du jeu.
- **Fonctionnalités**:
  - Initialisation de Pygame et de la fenêtre de jeu.
  - Gestion des événements utilisateur (clavier, souris).
  - Mise à jour et rendu des éléments du jeu.

### settings.py
- **Fonction**: Contient les constantes et paramètres globaux du jeu.
- **Description**: Définit les paramètres tels que la résolution de l'écran, les vitesses de déplacement, les textures, et les couleurs pour les différents types de terrain.
- **Fonctionnalités**:
  - Configuration des paramètres du joueur, des NPCs, et des armes.
  - Définition des textures et des couleurs pour les terrains.

### map.py
- **Fonction**: Gère la création et le chargement des cartes de mission.
- **Description**: Définit les cartes de mission avec des positions de départ et des angles pour le joueur.
- **Fonctionnalités**:
  - Chargement des cartes de mission.
  - Gestion des collisions avec les murs.

### player.py
- **Fonction**: Contient la logique du joueur.
- **Description**: Gère les mouvements du joueur, les interactions avec les objets, et la santé du joueur.
- **Fonctionnalités**:
  - Déplacement du joueur avec les touches WASD.
  - Gestion des dégâts et de la récupération de santé.
  - Contrôle de la souris pour regarder autour de soi.

### raycasting.py
- **Fonction**: Implémente le raycasting pour le rendu 3D.
- **Description**: Calcule les rayons pour déterminer les murs et les objets visibles à l'écran.
- **Fonctionnalités**:
  - Calcul des distances et des angles pour le rendu des murs.
  - Gestion des textures pour les murs.

### object_renderer.py
- **Fonction**: Gère le rendu des objets et des textures.
- **Description**: Dessine les murs, le sol, et les objets sur l'écran.
- **Fonctionnalités**:
  - Rendu des textures pour les murs et le sol.
  - Gestion des effets visuels (comme l'écran de sang).

### npc.py
- **Fonction**: Définit les comportements des personnages non-joueurs (NPCs).
- **Description**: Gère les mouvements et les interactions des NPCs avec le joueur.
- **Fonctionnalités**:
  - Comportement de poursuite et d'attaque des NPCs.
  - Gestion des animations pour les NPCs.

### weapon.py
- **Fonction**: Gère les armes et les mécaniques de tir.
- **Description**: Définit les propriétés des armes, comme les dégâts et les munitions.
- **Fonctionnalités**:
  - Tir et rechargement des armes.
  - Gestion des animations d'armes.

### menu.py
- **Fonction**: Gère les menus et les interactions utilisateur.
- **Description**: Affiche les menus principaux et les options de mission.
- **Fonctionnalités**:
  - Navigation dans les menus avec les touches fléchées.
  - Sélection des missions et des options.

### error_logger.py
- **Fonction**: Enregistre les erreurs et l'état du jeu pour le débogage.
- **Description**: Crée des fichiers de log pour suivre les erreurs et l'état du jeu.
- **Fonctionnalités**:
  - Enregistrement des erreurs avec des détails complets.
  - Suivi de l'état du joueur et des NPCs.

### object_handler.py
- **Fonction**: Gère les objets et les NPCs dans le jeu.
- **Description**: Initialise et met à jour les NPCs et les objets.
- **Fonctionnalités**:
  - Spawn des NPCs dans les missions.
  - Mise à jour des positions et des états des NPCs.

### pathfinding.py
- **Fonction**: Implémente l'algorithme de recherche de chemin pour les NPCs.
- **Description**: Calcule les chemins pour que les NPCs puissent se déplacer dans la carte.
- **Fonctionnalités**:
  - Recherche de chemin pour éviter les obstacles.

### sprite_object.py
- **Fonction**: Gère les sprites animés dans le jeu.
- **Description**: Charge et anime les sprites pour les objets et les NPCs.
- **Fonctionnalités**:
  - Animation des sprites pour les armes et les NPCs.

### sound.py
- **Fonction**: Gère les effets sonores et la musique du jeu.
- **Description**: Charge et joue les sons pour les actions du joueur et des NPCs.
- **Fonctionnalités**:
  - Jouer des sons pour les tirs, les dégâts, et les menus.

## Détail du Code - main.py

### Imports
- **import pygame as pg**: Importe la bibliothèque Pygame pour la gestion des graphismes et des événements.
- **import sys**: Importe le module sys pour accéder aux fonctionnalités du système, comme quitter le programme.
- **from settings import ***: Importe toutes les constantes et paramètres définis dans le fichier settings.py.
- **from map import ***: Importe les classes et fonctions liées à la gestion des cartes.
- **from player import ***: Importe les classes et fonctions liées au joueur.
- **from raycasting import ***: Importe les classes et fonctions pour le raycasting.
- **from object_renderer import ***: Importe les classes et fonctions pour le rendu des objets.
- **from sprite_object import ***: Importe les classes et fonctions pour les sprites animés.
- **from object_handler import ***: Importe les classes et fonctions pour gérer les objets et les NPCs.
- **from weapon import ***: Importe les classes et fonctions pour les armes.
- **from sound import ***: Importe les classes et fonctions pour les effets sonores.
- **from pathfinding import ***: Importe les classes et fonctions pour la recherche de chemin.
- **from menu import ***: Importe les classes et fonctions pour les menus.
- **from error_logger import ErrorLogger**: Importe la classe ErrorLogger pour enregistrer les erreurs.
- **import traceback**: Importe le module traceback pour obtenir des informations sur les erreurs.

### Classe Game
- **def __init__(self)**: Initialise la classe Game.
  - **pg.init()**: Initialise tous les modules Pygame.
  - **pg.mouse.set_visible(False)**: Cache le curseur de la souris.
  - **self.screen = pg.display.set_mode(RES)**: Crée la fenêtre de jeu avec la résolution définie dans settings.py.
  - **pg.event.set_grab(True)**: Capture la souris pour qu'elle ne puisse pas sortir de la fenêtre.
  - **self.clock = pg.time.Clock()**: Crée un objet Clock pour gérer le taux de rafraîchissement.
  - **self.delta_time = 1**: Initialise le delta_time pour les calculs de mouvement.
  - **self.global_trigger = False**: Initialise un déclencheur global pour les événements.
  - **self.global_event = pg.USEREVENT + 0**: Définit un événement personnalisé.
  - **pg.time.set_timer(self.global_event, 40)**: Définit un timer pour l'événement global.
  - **self.error_logger = ErrorLogger()**: Initialise le logger d'erreurs.
  - **self.debug = False**: Initialise le mode debug à False.
  - **self.new_game()**: Appelle la méthode new_game pour initialiser le jeu.
  - **self.error_logger.log_game_state(self)**: Enregistre l'état initial du jeu.

- **def new_game(self)**: Initialise une nouvelle partie.
  - **try**: Démarre un bloc try pour gérer les exceptions.
    - **self.map = Map(self)**: Crée une nouvelle carte.
    - **self.player = Player(self)**: Crée un nouveau joueur.
    - **self.object_renderer = ObjectRenderer(self)**: Initialise le rendu des objets.
    - **self.raycasting = RayCasting(self)**: Initialise le raycasting.
    - **self.object_handler = ObjectHandler(self)**: Initialise le gestionnaire d'objets.
    - **self.weapon = Weapon(self)**: Initialise l'arme.
    - **self.sound = Sound(self)**: Initialise les sons.
    - **self.pathfinding = PathFinding(self)**: Initialise la recherche de chemin.
    - **self.menu = Menu(self)**: Initialise le menu.
  - **except Exception as e**: Capture les exceptions.
    - **self.error_logger.log_error(...)**: Enregistre l'erreur.
    - **print(f"Error initializing new game: {e}")**: Affiche l'erreur.
    - **raise**: Relance l'exception.

- **def new_mission(self, mission_number)**: Gère les changements de mission.
  - **try**: Démarre un bloc try pour gérer les exceptions.
    - **if hasattr(self, 'object_handler')**: Vérifie si le gestionnaire d'objets existe.
      - **self.object_handler.npc_list.clear()**: Efface la liste des NPCs.
      - **self.object_handler.npc_positions.clear()**: Efface les positions des NPCs.
    - **success = self.map.load_mission(mission_number)**: Charge la nouvelle carte.
    - **if not success**: Vérifie si le chargement a échoué.
      - **self.error_logger.log_error(...)**: Enregistre l'erreur.
      - **return False**: Retourne False pour indiquer l'échec.
    - **if hasattr(self, 'player')**: Vérifie si le joueur existe.
      - **self.player.health = PLAYER_MAX_HEALTH**: Réinitialise la santé du joueur.
      - **self.player.rel = 0**: Réinitialise la position relative de la souris.
      - **self.player.health_recovery_delay = 700**: Réinitialise le délai de récupération de santé.
      - **self.player.x, self.player.y = MAPS[mission_number]['start_pos']**: Définit la position de départ du joueur.
      - **self.player.angle = MAPS[mission_number]['start_angle']**: Définit l'angle de départ du joueur.
      - **self.player.win = False**: Réinitialise l'état de victoire du joueur.
    - **self.object_handler = ObjectHandler(self)**: Réinitialise le gestionnaire d'objets.
    - **self.menu.menu_active = False**: Désactive le menu.
    - **pg.mouse.set_visible(False)**: Cache le curseur de la souris.
    - **pg.event.set_grab(True)**: Capture la souris.
    - **return True**: Retourne True pour indiquer le succès.
  - **except Exception as e**: Capture les exceptions.
    - **self.error_logger.log_error(...)**: Enregistre l'erreur.
    - **print(f"Error loading mission: {e}")**: Affiche l'erreur.
    - **return False**: Retourne False pour indiquer l'échec.

- **def update(self)**: Met à jour l'état du jeu.
  - **try**: Démarre un bloc try pour gérer les exceptions.
    - **if not self.menu.menu_active**: Vérifie si le menu n'est pas actif.
      - **self.player.update()**: Met à jour le joueur.
      - **self.raycasting.update()**: Met à jour le raycasting.
      - **self.object_handler.update()**: Met à jour le gestionnaire d'objets.
      - **self.weapon.update()**: Met à jour l'arme.
    - **else**: Si le menu est actif.
      - **self.menu.update()**: Met à jour le menu.
    - **pg.display.flip()**: Rafraîchit l'écran.
    - **self.delta_time = self.clock.tick(FPS)**: Met à jour le delta_time.
    - **pg.display.set_caption(f'{self.clock.get_fps() :.1f}')**: Met à jour le titre de la fenêtre avec le FPS.
    - **if self.clock.get_fps() < 30**: Vérifie si le FPS est bas.
      - **self.error_logger.log_game_state(self)**: Enregistre l'état du jeu.
  - **except Exception as e**: Capture les exceptions.
    - **self.error_logger.log_error(...)**: Enregistre l'erreur.
    - **print(f"Error in update loop: {e}")**: Affiche l'erreur.

- **def draw(self)**: Dessine les éléments du jeu.
  - **try**: Démarre un bloc try pour gérer les exceptions.
    - **if self.menu.menu_active**: Vérifie si le menu est actif.
      - **self.menu.draw()**: Dessine le menu.
    - **else**: Si le menu n'est pas actif.
      - **self.object_renderer.draw()**: Dessine les objets.
      - **self.weapon.draw()**: Dessine l'arme.
      - **if self.debug**: Vérifie si le mode debug est actif.
        - **self.map.draw()**: Dessine la carte.
        - **self.player.draw()**: Dessine le joueur.
  - **except Exception as e**: Capture les exceptions.
    - **self.error_logger.log_error(...)**: Enregistre l'erreur.
    - **print(f"Error drawing game elements: {e}")**: Affiche l'erreur.

- **def check_events(self)**: Vérifie les événements utilisateur.
  - **self.global_trigger = False**: Réinitialise le déclencheur global.
  - **for event in pg.event.get()**: Parcourt les événements.
    - **if event.type == pg.QUIT**: Vérifie si l'utilisateur a fermé la fenêtre.
      - **self.quit_game()**: Quitte le jeu.
    - **elif event.type == pg.KEYDOWN**: Vérifie si une touche a été pressée.
      - **if event.key == pg.K_ESCAPE**: Vérifie si la touche ESC a été pressée.
        - **self.menu.toggle()**: Bascule le menu.
      - **elif event.key == pg.K_F3**: Vérifie si la touche F3 a été pressée.
        - **self.debug = not self.debug**: Bascule le mode debug.
    - **elif event.type == self.global_event**: Vérifie si l'événement global a été déclenché.
      - **self.global_trigger = True**: Active le déclencheur global.
    - **if not self.menu.menu_active**: Vérifie si le menu n'est pas actif.
      - **self.player.single_fire_event(event)**: Gère les événements de tir du joueur.
    - **else**: Si le menu est actif.
      - **self.menu.handle_input(event)**: Gère les entrées du menu.

- **def quit_game(self)**: Quitte le jeu.
  - **pg.quit()**: Quitte Pygame.
  - **sys.exit()**: Quitte le programme.

- **def run(self)**: Exécute la boucle principale du jeu.
  - **while True**: Boucle infinie.
    - **self.check_events()**: Vérifie les événements.
    - **self.update()**: Met à jour l'état du jeu.
    - **self.draw()**: Dessine les éléments du jeu.

### Point d'Entrée
- **if __name__ == '__main__'**: Vérifie si le script est exécuté directement.
  - **try**: Démarre un bloc try pour gérer les exceptions.
    - **game = Game()**: Crée une instance de la classe Game.
    - **game.run()**: Exécute la boucle principale du jeu.
  - **except Exception as e**: Capture les exceptions.
    - **error_logger = ErrorLogger()**: Crée un logger d'erreurs.
    - **error_logger.log_error(...)**: Enregistre l'erreur.
    - **pg.quit()**: Quitte Pygame.
    - **raise e**: Relance l'exception.

## Détail du Code - settings.py

### Imports
- **import math**: Importe le module math pour les calculs mathématiques, notamment pour le FOV (Field of View).

### Paramètres du Jeu
- **RES = WIDTH, HEIGHT = 1600, 900**: Définit la résolution de la fenêtre du jeu (1600x900 pixels).
- **HALF_WIDTH = WIDTH // 2**: Calcule la moitié de la largeur pour les calculs de centrage.
- **HALF_HEIGHT = HEIGHT // 2**: Calcule la moitié de la hauteur pour les calculs de centrage.
- **FPS = 60**: Définit le nombre d'images par seconde (60 FPS).

### Paramètres du Joueur
- **PLAYER_POS = 1.5, 5.0**: Position de départ du joueur sur la carte.
- **PLAYER_ANGLE = 0**: Angle initial du joueur (en radians).
- **PLAYER_SPEED = 0.004**: Vitesse de déplacement du joueur.
- **PLAYER_ROT_SPEED = 0.002**: Vitesse de rotation du joueur.
- **PLAYER_SIZE_SCALE = 60**: Échelle de taille du joueur.
- **PLAYER_MAX_HEALTH = 100**: Santé maximale du joueur.
- **PLAYER_HEALTH_RECOVERY_DELAY = 700**: Délai de récupération de santé en millisecondes.

### Paramètres de la Souris
- **MOUSE_SENSITIVITY = 0.0003**: Sensibilité de la souris pour la rotation de la caméra.
- **MOUSE_MAX_REL = 40**: Mouvement relatif maximum de la souris.
- **MOUSE_BORDER_LEFT = 100**: Bordure gauche pour la capture de la souris.
- **MOUSE_BORDER_RIGHT = WIDTH - MOUSE_BORDER_LEFT**: Bordure droite pour la capture de la souris.

### Textures
- **FLOOR_TEXTURE = "resources/textures/grass1.png"**: Chemin vers la texture du sol.

### Paramètres du Raycasting
- **FOV = math.pi / 3**: Champ de vision (60 degrés).
- **HALF_FOV = FOV / 2**: Moitié du champ de vision.
- **NUM_RAYS = WIDTH // 2**: Nombre de rayons pour le raycasting.
- **HALF_NUM_RAYS = NUM_RAYS // 2**: Moitié du nombre de rayons.
- **DELTA_ANGLE = FOV / NUM_RAYS**: Angle entre chaque rayon.
- **MAX_DEPTH = 20**: Distance maximale de rendu.

### Paramètres de l'Écran
- **SCREEN_DIST = WIDTH // 2**: Distance de l'écran pour les calculs de perspective.
- **SCALE = WIDTH // NUM_RAYS**: Échelle pour le rendu des murs.

### Paramètres des Textures
- **TEXTURE_SIZE = 256**: Taille des textures en pixels.
- **HALF_TEXTURE_SIZE = TEXTURE_SIZE // 2**: Moitié de la taille des textures.

### Paramètres de la Carte
- **TILE_SIZE = 100**: Taille de chaque tuile de la carte en pixels.
- **MINIMAP_SCALE = 0.15**: Échelle de la minimap.

### Types de Terrain
- **EMPTY = 0**: Terrain vide.
- **WALL = 1**: Mur.
- **FOREST = 2**: Forêt.
- **CITY = 3**: Ville.
- **RIVER = 4**: Rivière.
- **ROAD = 5**: Route.
- **MILITARY = 6**: Zone militaire.
- **SAVANNA = 7**: Savane.
- **MOUNTAIN = 8**: Montagne.

### Couleurs des Terrains
- **TERRAIN_COLORS**: Dictionnaire associant chaque type de terrain à une couleur RGB.
  - **EMPTY**: Gris clair (200, 200, 200)
  - **WALL**: Gris foncé (80, 80, 80)
  - **FOREST**: Vert forêt (34, 139, 34)
  - **CITY**: Gris (128, 128, 128)
  - **RIVER**: Bleu royal (65, 105, 225)
  - **ROAD**: Brun selle (139, 69, 19)
  - **MILITARY**: Rouge foncé (139, 0, 0)
  - **SAVANNA**: Jaune pâle (238, 232, 170)
  - **MOUNTAIN**: Gris foncé (169, 169, 169)

### Textures des Terrains
- **TERRAIN_TEXTURES**: Dictionnaire associant chaque type de terrain à une texture.
  - **WALL**: "resources/textures/tree.png" (Arbres pour les murs)
  - **FOREST**: "resources/textures/tree.png" (Zones forestières)
  - **CITY**: "resources/textures/maison.png" (Bâtiments)
  - **RIVER**: "resources/textures/vague.png" (Eau)
  - **ROAD**: "resources/textures/grass.png" (Routes)
  - **MILITARY**: "resources/textures/base.png" (Bases militaires)

### Localisations Importantes
- **CAR_LOCATIONS**: Dictionnaire des villes importantes de la RCA avec leurs coordonnées.
  - **BANGUI**: (25, 15) - Capitale
  - **BIMBO**: (24, 16) - Deuxième plus grande ville
  - **BERBERATI**: (5, 12) - Troisième plus grande ville
  - **CARNOT**: (8, 10) - Ville importante
  - **BAMBARI**: (35, 12) - Ville centrale
  - **BOSSANGOA**: (15, 5) - Ville du nord

### Paramètres des NPCs
- **NPC_SPEED = 0.02**: Vitesse de déplacement des NPCs (légèrement plus lente que le joueur).
- **NPC_ATTACK_DIST = 6.0**: Distance d'attaque des NPCs.
- **NPC_MOVE_DIST_MIN = 3.0**: Distance minimale avant que le NPC ne s'éloigne.
- **NPC_MOVE_DIST_MAX = 8.0**: Distance maximale avant que le NPC ne se rapproche.

## Détail du Code - map.py

### Imports
- **import pygame as pg**: Importe la bibliothèque Pygame pour le rendu graphique.
- **from settings import ***: Importe toutes les constantes et paramètres définis dans settings.py.
- **import traceback**: Importe le module traceback pour la gestion des erreurs.

### Définition des Cartes
- **_ = False**: Définit une constante pour représenter les espaces vides dans les cartes.

### Dictionnaire MAPS
- **MAPS**: Dictionnaire contenant les différentes cartes de mission.
  - **Mission 1 - Military Base**:
    - **name**: "Military Base"
    - **map**: Matrice 16x9 représentant la carte
    - **start_pos**: (1.5, 5.0) - Position de départ du joueur
    - **start_angle**: 0 - Angle de départ du joueur
  - **Mission 2 - Bangui Streets**:
    - **name**: "Bangui Streets"
    - **map**: Matrice 16x9 avec des zones urbaines
    - **start_pos**: (8.0, 5.0)
    - **start_angle**: 0
  - **Mission 3 - River Operation**:
    - **name**: "River Operation"
    - **map**: Matrice 16x9 avec des zones fluviales
    - **start_pos**: (1.5, 1.5)
    - **start_angle**: 0

### Classe Map
- **def __init__(self, game)**:
  - Initialise la classe Map avec une référence au jeu
  - **self.game = game**: Stocke la référence au jeu
  - **self.current_mission = 1**: Définit la mission actuelle
  - **self.mini_map = MAPS[1]['map']**: Charge la première carte
  - **self.world_map = {}**: Initialise le dictionnaire de la carte mondiale
  - **self.rows = len(self.mini_map)**: Calcule le nombre de lignes
  - **self.cols = len(self.mini_map[0])**: Calcule le nombre de colonnes
  - **self.grid = [row[:] for row in self.mini_map]**: Crée une copie profonde de la grille
  - **self.get_map()**: Génère la carte mondiale
  - Gestion des erreurs avec try/except et logging

- **def load_mission(self, mission_number)**:
  - Charge une nouvelle carte de mission
  - **if mission_number in MAPS**: Vérifie si la mission existe
  - Met à jour les attributs de la carte
  - Retourne True si le chargement réussit, False sinon
  - Gestion des erreurs avec logging

- **def get_map(self)**:
  - Génère la carte mondiale à partir de la mini-carte
  - Crée un dictionnaire des positions avec leurs valeurs
  - Met à jour les dimensions de la carte
  - Gestion des erreurs avec logging

- **def draw(self)**:
  - Dessine la minimap en mode debug
  - **if self.game.debug**: Vérifie si le mode debug est actif
  - Dessine les tuiles remplies avec leurs couleurs respectives
  - Dessine la grille de superposition
  - Utilise les couleurs définies dans TERRAIN_COLORS

## Détail du Code - player.py

### Imports
- **from settings import ***: Importe toutes les constantes et paramètres définis dans settings.py.
- **import pygame as pg**: Importe la bibliothèque Pygame pour la gestion des événements et du rendu.
- **import math**: Importe le module math pour les calculs trigonométriques.
- **import traceback**: Importe le module traceback pour la gestion des erreurs.

#### Classe Player
- **def __init__(self, game)**:
  - Initialise la classe Player avec une référence au jeu
  - **self.game = game**: Stocke la référence au jeu
  - **self.x, self.y = PLAYER_POS**: Position initiale du joueur
  - **self.angle = PLAYER_ANGLE**: Angle initial du joueur
  - **self.health = PLAYER_MAX_HEALTH**: Santé initiale du joueur
  - **self.rel = 0**: Mouvement relatif de la souris
  - **self.shot = False**: État du tir
  - **self.health_recovery_delay = 700**: Délai de récupération de santé
  - **self.health_recovery_time**: Temps de la dernière récupération
  - **self.speed = PLAYER_SPEED**: Vitesse de déplacement
  - **self.rot_speed = PLAYER_ROT_SPEED**: Vitesse de rotation
  - **self.diag_move_corr = 1 / math.sqrt(2)**: Correction pour le mouvement diagonal
  - **self.win = False**: État de victoire

- **def take_damage(self, damage)**:
  - Gère les dégâts reçus par le joueur
  - Vérifie si le joueur est en vie
  - Réduit la santé et joue les effets sonores
  - Vérifie si le joueur est mort
  - Gestion des erreurs avec logging

- **def recover_health(self)**:
  - Gère la récupération de santé
  - Vérifie si le joueur est en vie
  - Vérifie le délai de récupération
  - Augmente la santé si les conditions sont remplies
  - Gestion des erreurs avec logging

- **def check_health_recovery_delay(self)**:
  - Vérifie si le délai de récupération est écoulé
  - Retourne True si le délai est écoulé, False sinon

- **def check_game_over(self)**:
  - Vérifie si le joueur est mort
  - Affiche l'écran de game over
  - Démarre une nouvelle partie

- **def get_damage(self, damage)**:
  - Alias pour take_damage

- **def single_fire_event(self, event)**:
  - Gère les événements de tir
  - Clic gauche pour tirer
  - Clic droit pour recharger

- **def check_wall(self, x, y)**:
  - Vérifie les collisions avec les murs
  - Retourne True si la position est valide

- **def movement(self)**:
  - Gère le mouvement du joueur
  - Calcule les vecteurs de mouvement
  - Applique la correction diagonale
  - Vérifie les collisions
  - Gestion des erreurs avec logging

- **def draw(self)**:
  - Dessine le joueur en mode debug
  - Affiche la position et la direction
  - Utilise des couleurs pour la visibilité

- **def mouse_control(self)**:
  - Gère le contrôle de la caméra avec la souris
  - Réinitialise la position de la souris aux bords
  - Limite la vitesse de rotation
  - Met à jour l'angle du joueur
  - Gestion des erreurs avec logging

- **def update(self)**:
  - Met à jour l'état du joueur
  - Appelle movement() et mouse_control()
  - Gère la récupération de santé
  - Log l'état du joueur si la santé est basse
  - Gestion des erreurs avec logging

- **@property def pos(self)**:
  - Retourne la position actuelle du joueur

- **@property def map_pos(self)**:
  - Retourne la position du joueur sur la carte

## Détail du Code - npc.py

#### Imports
- **from sprite_object import ***: Importe la classe AnimatedSprite pour l'héritage.
- **import pygame as pg**: Importe la bibliothèque Pygame pour le rendu et la gestion des événements.
- **import math**: Importe le module math pour les calculs trigonométriques.
- **import random**: Importe le module random pour les comportements aléatoires.
- **import time**: Importe le module time pour la gestion du temps.
- **import traceback**: Importe le module traceback pour la gestion des erreurs.

#### Classe NPC
- **def __init__(self, game, path, pos, scale, shift, animation_time)**:
  - Initialise la classe NPC en héritant de AnimatedSprite
  - **self.attack_images**: Charge les images d'attaque
  - **self.death_images**: Charge les images de mort
  - **self.idle_images**: Charge les images d'inactivité
  - **self.pain_images**: Charge les images de douleur
  - **self.walk_images**: Charge les images de marche
  - **self.health = 100**: Santé initiale
  - **self.alive = True**: État de vie
  - **self.pain = False**: État de douleur
  - **self.speed = NPC_SPEED**: Vitesse de déplacement
  - **self.size = 10**: Taille du NPC
  - **self.attack_damage = 10**: Dégâts d'attaque
  - **self.accuracy = 0.15**: Précision des tirs
  - **self.attack_dist = NPC_ATTACK_DIST**: Distance d'attaque
  - **self.attack_cooldown = 1000**: Délai entre les attaques
  - **self.last_attack = 0**: Temps de la dernière attaque
  - Gestion des erreurs avec try/except et logging

- **def create_placeholder_image(self, image_list)**:
  - Crée une image de remplacement si les sprites sont manquants
  - Utilise une surface rouge 64x64 pixels

- **def update(self)**:
  - Met à jour l'état du NPC
  - Vérifie le temps d'animation
  - Gère le mouvement si le NPC est en vie
  - Met à jour la position et l'angle du sprite
  - Gestion des erreurs avec logging

- **def movement(self)**:
  - Gère le mouvement du NPC
  - Calcule la distance au joueur
  - Détermine le comportement (poursuite, fuite, mouvement aléatoire)
  - Applique le mouvement avec gestion des collisions
  - Gestion des erreurs avec logging

- **def check_wall(self, x, y)**:
  - Vérifie les collisions avec les murs
  - Retourne True si la position est valide

- **def check_hit(self)**:
  - Vérifie si le NPC a été touché par une arme
  - Calcule la chance de toucher basée sur la distance et la précision
  - Réduit la santé et joue les effets sonores
  - Vérifie si le NPC est mort

- **@property def map_pos(self)**:
  - Retourne la position du NPC sur la carte

#### Classe SoldierNPC
- **def __init__(self, game, path, pos, scale, shift, animation_time)**:
  - Hérite de la classe NPC
  - Augmente les dégâts d'attaque à 15
  - Peut être étendue avec des propriétés spécifiques aux soldats

## Détail du Code - raycasting.py

#### Imports
- **import pygame as pg**: Importe la bibliothèque Pygame pour le rendu.
- **import math**: Importe le module math pour les calculs trigonométriques.
- **from settings import ***: Importe toutes les constantes et paramètres définis dans settings.py.
- **import traceback**: Importe le module traceback pour la gestion des erreurs.

#### Classe RayCasting
- **def __init__(self, game)**:
  - Initialise la classe RayCasting
  - **self.game = game**: Stocke la référence au jeu
  - **self.ray_casting_result = []**: Liste pour stocker les résultats du raycasting
  - **self.objects_to_render = []**: Liste des objets à rendre
  - **self.textures = self.game.object_renderer.wall_textures**: Textures des murs

- **def get_objects_to_render(self)**:
  - Prépare les objets à rendre à partir des résultats du raycasting
  - Gère la hauteur de projection des murs
  - Convertit les offsets en entiers pour les sous-surfaces
  - Crée des textures de fallback en cas d'erreur
  - Gestion des erreurs avec logging

- **def ray_cast(self)**:
  - Effectue le raycasting pour chaque rayon
  - Calcule les intersections horizontales et verticales
  - Détermine la texture et la profondeur pour chaque rayon
  - Applique la correction de l'effet fishbowl
  - Calcule la hauteur de projection
  - Gestion des erreurs avec logging

- **def ray_cast_player_npc(self)**:
  - Vérifie si le joueur est visible par un NPC
  - Calcule la distance et l'angle vers le joueur
  - Lance plusieurs rayons pour vérifier la visibilité
  - Gère les intersections horizontales et verticales
  - Retourne True si le joueur est visible

- **def can_see_player(self)**:
  - Vérifie si le joueur est dans le champ de vision du NPC
  - Utilise ray_cast_player_npc pour la détection
  - Gère les cas spéciaux (même position, etc.)

- **def update(self)**:
  - Met à jour l'état du raycasting
  - Appelle ray_cast() pour calculer les nouveaux rayons
  - Appelle get_objects_to_render() pour préparer le rendu

## Détail du Code - object_renderer.py

#### Imports
- **import pygame as pg**: Importe la bibliothèque Pygame pour le rendu.
- **from settings import ***: Importe toutes les constantes et paramètres définis dans settings.py.
- **import os**: Importe le module os pour la gestion des chemins de fichiers.
- **import traceback**: Importe le module traceback pour la gestion des erreurs.

#### Classe ObjectRenderer
- **def __init__(self, game)**:
  - Initialise la classe ObjectRenderer
  - **self.game = game**: Stocke la référence au jeu
  - **self.screen = game.screen**: Référence à l'écran du jeu
  - **self.wall_textures**: Charge les textures des murs
  - **self.sky_image**: Charge l'image du ciel
  - **self.sky_offset**: Offset pour le défilement du ciel
  - **self.floor_surface**: Surface pour le sol
  - **self.water_texture**: Texture de l'eau
  - **self.water_offset**: Offset pour l'animation de l'eau
  - **self.blood_screen**: Texture pour l'effet de sang
  - **self.crosshair**: Curseur de visée
  - **self.font**: Police pour l'interface
  - **self.game_over_image**: Image de game over
  - **self.win_image**: Image de victoire
  - Gestion des erreurs avec fallback pour chaque texture

- **def create_text_screen(self, text, color)**:
  - Crée un écran de texte comme fallback
  - Utilise une surface noire avec du texte centré
  - Retourne la surface créée

- **def create_crosshair(self)**:
  - Crée le curseur de visée
  - Dessine une croix blanche sur une surface transparente
  - Retourne la surface créée

- **def draw(self)**:
  - Dessine tous les éléments du jeu
  - Appelle les méthodes de rendu pour chaque élément
  - Gère les effets visuels (sang, game over, victoire)
  - Gestion des erreurs avec logging

- **def win(self)**:
  - Affiche l'écran de victoire si le joueur a gagné

- **def game_over(self)**:
  - Affiche l'écran de game over si le joueur est mort

- **def player_damage(self)**:
  - Gère l'effet visuel des dégâts
  - Ajuste l'alpha de l'effet de sang
  - Gestion des erreurs avec logging

- **def draw_player_health(self)**:
  - Affiche la santé du joueur
  - Dessine une barre de vie
  - Affiche le texte de la santé

- **def draw_weapon_ammo(self)**:
  - Affiche les munitions de l'arme
  - Dessine une barre de munitions
  - Affiche le texte des munitions

- **def draw_background(self)**:
  - Dessine le ciel avec effet de parallaxe
  - Dessine le sol

- **def render_walls(self)**:
  - Rend les murs à partir des résultats du raycasting

- **def render_game_objects(self)**:
  - Rend les objets du jeu (sprites et NPCs)
  - Trie les objets par distance
  - Gestion des erreurs avec logging

- **@staticmethod def load_wall_textures(self)**:
  - Charge les textures des murs
  - Gère les erreurs de chargement
  - Retourne un dictionnaire des textures

## Détail du Code - menu.py

#### Imports
- **import pygame as pg**: Importe la bibliothèque Pygame pour le rendu et la gestion des événements.
- **from map import MAPS**: Importe les cartes de mission.
- **from settings import ***: Importe toutes les constantes et paramètres définis dans settings.py.
- **import traceback**: Importe le module traceback pour la gestion des erreurs.

#### Classe Menu
- **def __init__(self, game)**:
  - Initialise la classe Menu
  - **self.game = game**: Stocke la référence au jeu
  - **self.font**: Police pour les titres
  - **self.font_small**: Police pour le texte normal
  - **self.menu_active = True**: État du menu
  - **self.current_mission = 1**: Mission actuelle
  - **self.total_missions = 3**: Nombre total de missions
  - **self.in_main_menu = True**: État du menu principal
  - **self.main_options**: Options du menu principal
  - **self.mission_options**: Options de sélection de mission
  - **self.control_options**: Options du menu des contrôles
  - **self.selected_option = 0**: Option sélectionnée
  - **self.current_menu**: Menu actuellement affiché
  - **self.background**: Fond semi-transparent
  - **self.select_sound**: Son de sélection
  - **self.confirm_sound**: Son de confirmation
  - Gestion des erreurs avec logging

- **def draw(self)**:
  - Dessine le menu ou les informations de mission
  - Gère l'affichage du fond, du titre et des options
  - Change les couleurs pour l'option sélectionnée
  - Gestion des erreurs avec logging

- **def handle_input(self, event)**:
  - Gère les entrées utilisateur
  - Gère les touches haut/bas pour la navigation
  - Gère la touche Entrée pour la sélection
  - Gère la touche Échap pour revenir en arrière
  - Gestion des erreurs avec logging

- **def update(self)**:
  - Met à jour l'état du menu
  - Réservé pour les animations ou effets futurs

- **def handle_selection(self)**:
  - Gère la sélection en fonction du menu actuel
  - Appelle les gestionnaires appropriés

- **def handle_main_menu(self)**:
  - Gère les sélections du menu principal
  - Démarre le jeu, change de menu ou quitte
  - Gestion des erreurs avec logging

- **def handle_mission_select(self)**:
  - Gère la sélection des missions
  - Démarre la mission sélectionnée
  - Gestion des erreurs avec logging

- **def handle_controls(self)**:
  - Gère le menu des contrôles
  - Permet de revenir au menu principal
  - Gestion des erreurs avec logging

- **def start_game(self, mission_number)**:
  - Démarre le jeu avec la mission sélectionnée
  - Désactive le menu et cache le curseur
  - Gestion des erreurs avec logging

- **def toggle(self)**:
  - Bascule l'état du menu
  - Affiche/cache le curseur de la souris

## Détail du Code - weapon.py

#### Imports
- **from sprite_object import AnimatedSprite**: Importe la classe AnimatedSprite pour l'héritage.
- **from settings import ***: Importe toutes les constantes et paramètres définis dans settings.py.
- **import pygame as pg**: Importe la bibliothèque Pygame pour le rendu.
- **from collections import deque**: Importe la structure de données deque pour les animations.
- **import math**: Importe le module math pour les calculs.
- **import os**: Importe le module os pour la gestion des chemins de fichiers.

#### Classe Weapon
- **def __init__(self, game, path, scale, animation_time)**:
  - Initialise la classe Weapon en héritant de AnimatedSprite
  - **self.images**: File d'attente pour les images d'animation
  - **weapon_dir**: Chemin vers les sprites de l'arme
  - **self.weapon_pos**: Position de l'arme à l'écran
  - **self.reloading = False**: État de rechargement
  - **self.damage = 25**: Dégâts de l'arme
  - **self.max_ammo = 30**: Munitions maximales
  - **self.current_ammo**: Munitions actuelles
  - **self.frame_counter**: Compteur de frames
  - **self.shot = False**: État du tir
  - **self.last_shot**: Temps du dernier tir
  - **self.shot_delay = 100**: Délai entre les tirs
  - **self.state = 0**: État de l'animation
  - **self.auto = True**: Mode automatique

- **def update(self)**:
  - Met à jour l'état de l'arme
  - Vérifie le temps d'animation
  - Vérifie les tirs
  - Anime l'arme

- **def check_shot(self)**:
  - Vérifie si le joueur tire
  - Vérifie le délai entre les tirs
  - Réduit les munitions
  - Joue le son de tir
  - Met à jour l'état du tir

- **def reload(self)**:
  - Gère le rechargement de l'arme
  - Vérifie si le rechargement est possible
  - Joue le son de rechargement
  - Met à jour l'état de rechargement

- **def animate(self)**:
  - Gère l'animation de l'arme
  - Anime le rechargement
  - Anime le tir
  - Réinitialise l'état

- **def draw(self)**:
  - Dessine l'arme à l'écran
  - Affiche le compteur de munitions
  - Utilise le style PP19 Bizon

## Détail du Code - object_handler.py

#### Imports
- **from sprite_object import ***: Importe les classes de sprites.
- **from npc import ***: Importe les classes de NPCs.
- **import random**: Importe le module random pour le placement aléatoire.
- **import traceback**: Importe le module traceback pour la gestion des erreurs.

#### Classe ObjectHandler
- **def __init__(self, game)**:
  - Initialise la classe ObjectHandler
  - **self.game = game**: Stocke la référence au jeu
  - **self.sprite_list = []**: Liste des sprites
  - **self.npc_list = []**: Liste des NPCs
  - **self.npc_positions = {}**: Positions des NPCs
  - **mission_enemies**: Nombre d'ennemis par mission
  - **self.enemies**: Nombre d'ennemis pour la mission actuelle
  - Gestion des erreurs avec logging

- **def spawn_npc(self)**:
  - Gère l'apparition des NPCs
  - **mission_positions**: Positions prédéfinies pour chaque mission
  - Vérifie la validité des positions
  - Crée les NPCs aux positions valides
  - Gestion des erreurs avec logging

- **def update(self)**:
  - Met à jour l'état des objets
  - Met à jour les sprites
  - Met à jour les NPCs
  - Suit les positions des NPCs
  - Vérifie la condition de victoire
  - Gestion des erreurs avec logging

- **def add_npc(self, npc)**:
  - Ajoute un NPC à la liste

- **def add_sprite(self, sprite)**:
  - Ajoute un sprite à la liste

## Détail du Code - error_logger.py

### Imports
- **import os**: Pour la gestion des fichiers et répertoires
- **import traceback**: Pour la gestion des erreurs
- **from datetime import datetime**: Pour la gestion des timestamps

### Classe ErrorLogger
- **def __init__(self)**:
  - Initialise la classe ErrorLogger
  - Crée le répertoire 'game_logs' s'il n'existe pas
  - Crée un nouveau fichier de log avec la date actuelle
  - Écrit l'en-tête du fichier de log

- **def log_error(self, error_type, message, location="", attributes=None)**:
  - Enregistre une erreur avec tous les détails
  - **error_type**: Type d'erreur
  - **message**: Message d'erreur
  - **location**: Emplacement de l'erreur
  - **attributes**: Informations supplémentaires
  - Écrit les détails dans le fichier de log

- **def log_player_state(self, player)**:
  - Enregistre l'état du joueur
  - Position, santé, angle
  - Attributs liés à la santé
  - Écrit les informations dans le fichier de log

- **def log_npc_state(self, npc)**:
  - Enregistre l'état d'un NPC
  - Type de NPC, position
  - Tous les attributs du NPC
  - Écrit les informations dans le fichier de log

- **def log_game_state(self, game_instance)**:
  - Enregistre l'état général du jeu
  - FPS, position du joueur
  - Carte actuelle, nombre de NPCs actifs
  - Écrit les informations dans le fichier de log

## Conclusion
Ce document fournit une explication détaillée de chaque partie du code du projet Operation Anti-Balaka. Si vous avez des questions ou besoin de plus d'informations sur une partie spécifique, n'hésitez pas à demander ! 