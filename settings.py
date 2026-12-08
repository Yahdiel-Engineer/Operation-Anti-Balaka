import math

# game settings
RES = WIDTH, HEIGHT = 1600, 900
HALF_WIDTH = WIDTH // 2
HALF_HEIGHT = HEIGHT // 2
FPS = 60

# player settings
PLAYER_POS = 1.5, 5.0  # Starting position
PLAYER_ANGLE = 0
PLAYER_SPEED = 0.004
PLAYER_ROT_SPEED = 0.002
PLAYER_SIZE_SCALE = 60
PLAYER_MAX_HEALTH = 100
PLAYER_HEALTH_RECOVERY_DELAY = 700  # milliseconds

# mouse settings
MOUSE_SENSITIVITY = 0.0003
MOUSE_MAX_REL = 40
MOUSE_BORDER_LEFT = 100
MOUSE_BORDER_RIGHT = WIDTH - MOUSE_BORDER_LEFT

FLOOR_TEXTURE = "resources/textures/grass1.png"

# Ray Casting settings
FOV = math.pi / 3
HALF_FOV = FOV / 2
NUM_RAYS = WIDTH // 2
HALF_NUM_RAYS = NUM_RAYS // 2
DELTA_ANGLE = FOV / NUM_RAYS
MAX_DEPTH = 20

# Screen parameters
SCREEN_DIST = WIDTH // 2
SCALE = WIDTH // NUM_RAYS

# Texture settingsx
TEXTURE_SIZE = 256
HALF_TEXTURE_SIZE = TEXTURE_SIZE // 2

# CAR Map settings
TILE_SIZE = 100  # Size of each map tile in pixels
MINIMAP_SCALE = 0.15  # Slightly smaller to fit the larger map

# Terrain types
EMPTY = 0
WALL = 1
FOREST = 2
CITY = 3
RIVER = 4
ROAD = 5
MILITARY = 6
SAVANNA = 7
MOUNTAIN = 8

# Terrain colors (for debugging and minimap)
TERRAIN_COLORS = {
    EMPTY: (200, 200, 200),    # Light gray
    WALL: (80, 80, 80),        # Dark gray
    FOREST: (34, 139, 34),     # Forest green
    CITY: (128, 128, 128),     # Gray
    RIVER: (65, 105, 225),     # Royal blue
    ROAD: (139, 69, 19),       # Saddle brown
    MILITARY: (139, 0, 0),     # Dark red
    SAVANNA: (238, 232, 170),  # Pale goldenrod
    MOUNTAIN: (169, 169, 169)   # Dark gray
}

# Texture paths for different terrain types
TERRAIN_TEXTURES = {
    WALL: "resources/textures/tree.png",      # Trees for walls
    FOREST: "resources/textures/tree.png",    # Forest areas
    CITY: "resources/textures/maison.png",    # Buildings
    RIVER: "resources/textures/vague.png",    # Water
    ROAD: "resources/textures/grass.png",     # Roads
    MILITARY: "resources/textures/base.png",  # Military bases
}

# Important CAR locations (coordinates in tile units)
CAR_LOCATIONS = {
    'BANGUI': (25, 15),        # Capital city
    'BIMBO': (24, 16),         # Second largest city
    'BERBERATI': (5, 12),      # Third largest city
    'CARNOT': (8, 10),         # Important town
    'BAMBARI': (35, 12),       # Central city
    'BOSSANGOA': (15, 5),      # Northern city
}

# NPC settings
NPC_SPEED = 0.02  # Slightly slower than player
NPC_ATTACK_DIST = 6.0  # Attack distance
NPC_MOVE_DIST_MIN = 3.0  # Minimum distance before moving away
NPC_MOVE_DIST_MAX = 8.0  # Maximum distance before moving closerimport math

# game settings
RES = WIDTH, HEIGHT = 1600, 900
HALF_WIDTH = WIDTH // 2
HALF_HEIGHT = HEIGHT // 2
FPS = 60

# player settings
PLAYER_POS = 1.5, 5.0  # Starting position
PLAYER_ANGLE = 0
PLAYER_SPEED = 0.004
PLAYER_ROT_SPEED = 0.002
PLAYER_SIZE_SCALE = 60
PLAYER_MAX_HEALTH = 100
PLAYER_HEALTH_RECOVERY_DELAY = 700  # milliseconds

# mouse settings
MOUSE_SENSITIVITY = 0.0003
MOUSE_MAX_REL = 40
MOUSE_BORDER_LEFT = 100
MOUSE_BORDER_RIGHT = WIDTH - MOUSE_BORDER_LEFT

FLOOR_TEXTURE = "resources/textures/grass1.png"

# Ray Casting settings
FOV = math.pi / 3
HALF_FOV = FOV / 2
NUM_RAYS = WIDTH // 2
HALF_NUM_RAYS = NUM_RAYS // 2
DELTA_ANGLE = FOV / NUM_RAYS
MAX_DEPTH = 20

# Screen parameters
SCREEN_DIST = WIDTH // 2
SCALE = WIDTH // NUM_RAYS

# Texture settingsx
TEXTURE_SIZE = 256
HALF_TEXTURE_SIZE = TEXTURE_SIZE // 2

# CAR Map settings
TILE_SIZE = 100  # Size of each map tile in pixels
MINIMAP_SCALE = 0.15  # Slightly smaller to fit the larger map

# Terrain types
EMPTY = 0
WALL = 1
FOREST = 2
CITY = 3
RIVER = 4
ROAD = 5
MILITARY = 6
SAVANNA = 7
MOUNTAIN = 8

# Terrain colors (for debugging and minimap)
TERRAIN_COLORS = {
    EMPTY: (200, 200, 200),    # Light gray
    WALL: (80, 80, 80),        # Dark gray
    FOREST: (34, 139, 34),     # Forest green
    CITY: (128, 128, 128),     # Gray
    RIVER: (65, 105, 225),     # Royal blue
    ROAD: (139, 69, 19),       # Saddle brown
    MILITARY: (139, 0, 0),     # Dark red
    SAVANNA: (238, 232, 170),  # Pale goldenrod
    MOUNTAIN: (169, 169, 169)   # Dark gray
}

# Texture paths for different terrain types
TERRAIN_TEXTURES = {
    WALL: "resources/textures/tree.png",      # Trees for walls
    FOREST: "resources/textures/tree.png",    # Forest areas
    CITY: "resources/textures/maison.png",    # Buildings
    RIVER: "resources/textures/vague.png",    # Water
    ROAD: "resources/textures/grass.png",     # Roads
    MILITARY: "resources/textures/base.png",  # Military bases
}

# Important CAR locations (coordinates in tile units)
CAR_LOCATIONS = {
    'BANGUI': (25, 15),        # Capital city
    'BIMBO': (24, 16),         # Second largest city
    'BERBERATI': (5, 12),      # Third largest city
    'CARNOT': (8, 10),         # Important town
    'BAMBARI': (35, 12),       # Central city
    'BOSSANGOA': (15, 5),      # Northern city
}

# NPC settings
NPC_SPEED = 0.02  # Slightly slower than player
NPC_ATTACK_DIST = 6.0  # Attack distance
NPC_MOVE_DIST_MIN = 3.0  # Minimum distance before moving away
NPC_MOVE_DIST_MAX = 8.0  # Maximum distance before moving closer