from functools import partial
import random

from game.scripts.event_related.event_executor import EventExecutor
from game.scripts.event_related.action_event import ActionEvent
from game.scripts.event_related.environment_action_event import EnvActionEvent
from game.scripts.modloader.environment_related.environment_spawnable_prefab import EnvSpawnablePrefab
from game.scripts.modloader.environment_related.environment_spawnable import EnvSpawnable
from game.scripts.alarm import Alarm

from scripts.core.settings import WIDTH, GAME_WINDOW_SIZE

class EnvironmentActioneventExecutor(EventExecutor):
    def __init__(self, appInstance, actionList:list[EnvActionEvent]):
        super().__init__(appInstance, actionList)

        self.loaded_prefabs = {}

        # initial prefab load
        for prefab_name, prefab in self.app.modloader.get_env_objects().items():
            self.add_prefab(prefab)

    def add_prefab(self, objectPrefab:EnvSpawnablePrefab) -> None:
        if not objectPrefab.spawnableName in self.loaded_prefabs.keys():
            self.loaded_prefabs[objectPrefab.spawnableName] = objectPrefab

        else:
            print(f"{__name__}: spawnable prefab '{objectPrefab.spawnableName}' has already been added to this level's env event executor")

    def get_prefab(self, prefabName:str) -> EnvSpawnablePrefab | None:
        if prefabName in self.loaded_prefabs.keys():
            return self.loaded_prefabs.get(prefabName)

        else:
            print(f"{__name__}: couldn't find spawnable prefab '{prefabName}'")

    def _execute_event(self, event:EnvActionEvent):
        match event.atype:
            case self.action_type.ACTION_ENV_SPAWN:
                try:
                    # get env spawnable params
                    spawnable_name = event.get_param("spawnable")
                    spawnable_layer = event.get_param("layer")
                    spawnable_rotation = event.get_param("rotation_initial")
                    spawnable_pos = event.get_param("position")

                    # get prefab from params
                    prefab = self.get_prefab(spawnable_name)

                    # create object from prefab
                    spawnable = prefab.create_spawnable(
                        (
                            (WIDTH - GAME_WINDOW_SIZE[0]) / 2 + spawnable_pos[0],
                            spawnable_pos[1]
                        ),
                        spawnable_layer,
                        spawnable_rotation
                    )

                    # add object into game (spawn)
                    self.app.get_gamestate().spawn_env_object(
                        spawnable
                    )

                except Exception as e:
                    print(f"{__name__}: couldn't spawn environment object. Error:\n{e}")
