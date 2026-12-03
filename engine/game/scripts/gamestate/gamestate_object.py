from time import time

from engine.game.scripts.modloader.roket_body_related.roket_body import RoketBody
from engine.game.scripts.modloader.roket_spawnable_related.spawnable_object import SpawnableObject
from engine.game.scripts.modloader.environment_related.environment_spawnable import EnvSpawnable
from engine.game.scripts.modloader.obstacle_related.obstacle import Obstacle
from engine.game.scripts.modloader.level_related.level import Level
from engine.game.scripts.modloader.environment_related.environment import Environment
from engine.game.scripts.event_related.environment_probability_event_executor import EnvironmentProbabilityExecutor
from engine.game.scripts.event_related.environment_actionevent_event_executor import EnvironmentActioneventExecutor

from scripts.core.settings import WIDTH, HEIGHT

class GameState:
    def __init__(self, appInstance, body:RoketBody, level:Level):
        self.app = appInstance

        self.roket_body:RoketBody = body
        self.static_level:Level = level # contains consequent levels with all their environments, obstacle rules, spawnable rules, etc

        self.spawnables:dict[int, SpawnableObject] = None # id and spawnable (body or enemy)

        # environment
        self.static_environments:dict[str, Environment] = level.stages
        self.active_environment:Environment = None # contains background, planets, stars, etc
        self.environment_objects = []

        # executors
        self.envProbabilityExecutor = EnvironmentProbabilityExecutor(self.app, list(self.static_level.get_active_stage().get_environment().get_random_object_events().values())) # oh lawd have mercy-
        self.envActioneventExecutor = EnvironmentActioneventExecutor(self.app, list(self.static_level.get_active_stage().get_environment().get_forced_object_events().values()))
        self.spawnableProbabilityExecutor = None
        self.spawnableActioneventExecutor = None

        self._start_time = 0
        self._last_game_time = 0
        self._game_time = 0

        self._time_paused = False
        self.unpause_time()

    def _get_time_paused(self):
        return self._time_paused

    def _update_game_time(self): # time getter below with the others
        if not self._time_paused:
            self._game_time = time() - self._start_time + self._last_game_time

    def pause_time(self):
        self._time_paused = True

        self._last_game_time = self._game_time + self._last_game_time
        self._game_time = self._last_game_time

    def unpause_time(self):
        self._time_paused = False

        self._start_time = time()

    def _update_env_objects(self):
        for env_object_index in range(len(self.environment_objects)):
            env_object:EnvSpawnable = self.environment_objects[env_object_index]

            env_object.update()

            # remove objects off screen ## will eventually have to handle sideways moving objects too
            if env_object.pos[1] > HEIGHT + env_object.size * env_object.sizeMult and env_object.speed[1] > 0:
                self.environment_objects[env_object_index] = None

            elif env_object.pos[1] < 0 - env_object.size * env_object.sizeMult and env_object.speed[1] < 0:
                self.environment_objects[env_object_index] = None

        # remove pass
        self.environment_objects = [i for i in self.environment_objects if i is not None]

    def _render_env_objects(self):
        for env_object_index in range(len(self.environment_objects)):
            env_object:EnvSpawnable = self.environment_objects[env_object_index]

            env_object.render()

    def update(self):
        # tick
        self._update_game_time()

        # executors
        self.envProbabilityExecutor.update()
        self.envActioneventExecutor.update()

        # spawnables
        self._update_env_objects()

    def render(self):
        self._render_env_objects()


    # GETTERS

    def get_roket_body(self):
        return self.roket_body
    
    def get_obstacles(self):
        return self.obstacles
    
    def get_spawnables(self):
        return self.spawnables
    
    def get_static_levels(self):
        return self.static_levels
    
    def get_environment(self):
        return self.active_environment

    def get_game_time(self):
        return self._game_time
    
    # ADDERS!!!

    def spawn_env_object(self, objectToAdd:SpawnableObject):
        self.environment_objects.append(objectToAdd)

    def add_obstacle(self, obstacleToAdd:Obstacle) -> None:
        self.obstacles.append(obstacleToAdd)

    def add_spawnable(self, spawnableToAdd:SpawnableObject) -> int:
        self.spawnables[id(spawnableToAdd), spawnableToAdd]

        return id(spawnableToAdd)

    # SETTERS ???
    def set_something_on_fire(self):
        print("aaah it burns")