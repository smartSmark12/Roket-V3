NGF_VERSION = "0.0.4s"
GAME_NAME = "Roket V3!"
GAME_VERSION = "3.0.1"
GAME_VERSION_HINT = "Hydrogen"

WIDTH = 1920
HEIGHT = 1080

RESOLUTION = (WIDTH, HEIGHT)
IN_FULLSCREEN = False

EXTENDED_DEBUG_ENABLED = False

# rendering options
FPS_LOGIC_LIMIT:int = 400#120           # limits UPS ## TBA
FPS_RENDER_LIMIT:int = 0            # limits rendered FPS
SYNC_UPS_FPS:bool = 1               # should client synchronize UPS and FPS? (leads to better UPS-FPS ratio) - EXPERIMENTAL!!
RENDER_LAYERS:int = 20              # set how many layers your game uses; start from 0, empty layers usually don't impact performance much
MULTITHREADED_RENDERING:bool = False # use a newer multithreaded rendering method - EXPERIMENTAL

OGL_ENABLED:bool = 0                # opengl implementation for shader support (currently resource heavy)
DEFAULT_SHADER_PATH:str = "./engine/shaders/default" # adds '.vert' & '.frag' automatically

DEFAULT_SPRITE_PATH:str = "./engine/scripts/sprites_to_load.py"
DEFAULT_SPRITE_JSON_PATH:str = "./engine/scripts/json/sprites_to_load.json"
DEFAULT_MUSIC_JSON_PATH:str = "./engine/scripts/json/music_to_load.json"
DEFAULT_ANIMATION_PATH:str = "./engine/scripts/animations_to_create.py"

# scene settings
DEFAULT_SCENE_NAME = "main_menu"         # the default rendered/active scene

DEBUG_OVERLAY_UPDATE_TIMEOUT = 0.25
MAX_CACHED_SIZE = 360*4                 # limit for sprite rotation caching ## will be replaced by the new renderer hopefully

## game default settings cause me be lazy :33
DEFAULT_LOCALIZATION_CODE = "en"
DEFAULT_LOCALIZATION_PATH = "engine/game/internal_mods/core/en.json"
LOCALIZATION_PATH = "./engine/game/localization/"
LOCALIZATION_POSTFIX = ".json"

DEFAULT_KEYBIND_PATH = "./engine/game/settings/roket_keybinds_template.json" # used if no other config is present as a copy source
ACTIVE_KEYBIND_PATH = "./engine/game/settings/roket_keybinds.json"

DEFAULT_SETTINGS_PATH = "engine/game/settings/roket_settings_template.json" # same as the keybind config failsafe
ACTIVE_SETTINGS_PATH = "engine/game/settings/roket_settings.json"

PERSISTENT_DATA_PATH = "engine/game/settings/persistent.json"

DEFAULT_FONT_PATH = "engine/game/assets/fonts/Monocraft.otf"

DEFAULT_MOD_PATH = "mods"
DEFAULT_CORE_MOD_PATH = "engine/game/internal_mods/core/"
DEFAULT_ROKET_BODY_PATH = "engine/game/roket_configs/roket_bodies/default_roket_bodies.json"
DEFAULT_ROKET_MODULE_PATH = "engine/game/roket_configs/roket_modules/default_roket_modules.json"
DEFAULT_ROKET_MODULE_TYPE_PATH = "engine/game/roket_configs/roket_module_types/default_roket_module_types.json"
DEFAULT_ROKET_SPAWNABLE_PATH = "engine/game/roket_configs/roket_spawnables/default_roket_spawnables.json"

INTERNAL_SPRITE_PATH = "engine/game/assets/"
EXTERNAL_SPRITE_PATH = "mods/"

MODULE_DEFAULT_SIZE = [100,100]

# UI settings
GAME_WINDOW_SIZE = (HEIGHT, HEIGHT) # 1:1 aspect

SLOTS_IN_SHIP_MOD_PAGE = 4
SLOTS_IN_SHIP_MOD_STORAGE_PAGE = [4, 6]
MOD_SLOT_TITLE_LENGTH = 15

TITLE_PLANET_SPAWNING_PERIOD        = 8
TITLE_PLANET_SPAWNING_ANTICHANCE    = 5 # its more like 1/antichance is the chance, so
TITLE_PLANET_SPEED                  = (20, 20)
TITLE_PLANET_SIZE_MIN_MAX           = (100, 200)
TITLE_PLANET_ROT_MIN_MAX_DEGREES    = 10
TITLE_PLANET_ROT_SPEED_MIN_MAX      = (-2, 2)
TITLE_PLANET_TYPES                  = 3
TITLE_STAR_SPAWNING_PERIOD          = 1
TITLE_STAR_SPEED                    = (100, 100)
TITLE_STAR_SIZE                     = 60
TITLE_STAR_ROT_SPEED_MIN_MAX        = (5, 30)
TITLE_COMET_SPAWNING_ANTICHANCE     = 20
TITLE_STAR_WARMUP_CYCLES            = 100

POPUP_WINDOW_SIZE = [640, 400]
POPUP_WINDOW_TEXT_LENGTH = 32

BUTTON_COLOR_SUBTRACT_COLOR = (30, 30, 30)

# font settings
BUTTON_FONT_SIZE = 36                 # all font sizes are gamespace; rescaled to fit the active res
H1_FONT_SIZE = 160
VERSION_FONT_SIZE = 20
GAMEMODE_FONT_SIZE = 50
SCENE_LABEL_FONT_SIZE = 60
SHIP_MODIFICATION_SLOT_FONT_SIZE = 28

# server settings
SERVER_CONNECTIONS:int = 4          # max connections the server will expect at start
SERVER_DATA_SIZE:int = 1024*16      # max bytesize the client will send and accept
SERVER_UPS:int = 60
SERVER_DELTA:float = (1000/SERVER_UPS)/1000   # minimum time delay between sending packets
SERVER_TIMEOUT:int = 5              # max time of no response from server before kicking player

# server debug settings
SERVER_LOCAL_SERVER:bool = 1         # whether to connect to a local server or to an external one
SERVER_IP:str = None                # external server IP