from functools import partial
import random

from game.scripts.event_related.event_executor import EventExecutor
from game.scripts.event_related.action_event import ActionEvent
from game.scripts.event_related.environment_action_event import EnvActionEvent
from game.scripts.modloader.environment_related.environment_spawnable_prefab import EnvSpawnablePrefab
from game.scripts.modloader.environment_related.environment_spawnable import EnvSpawnable
from game.scripts.alarm import Alarm

from scripts.core.settings import WIDTH, GAME_WINDOW_SIZE

class EnvironmentProbabilityExecutor(EventExecutor):
    def __init__(self, appInstance, actionList:list[EnvActionEvent]):
        super().__init__(appInstance, actionList)

        self.loaded_prefabs = {}
        self.prefab_timers:dict[str, Alarm] = {}

        # generate alarms from actions
        for action_index in range(len(self.actionlist)):
            action:EnvActionEvent = self.actionlist[action_index]

            alarm = Alarm(
                f"actionEvent_alarm_{str(action_index)}",
                action.get_param("period"),
                partial(self._execute_event, action),
                True
            )

            self.prefab_timers[id(alarm)] = alarm 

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

    def _validate_condition(self, event:ActionEvent): # we mght do a bit of tomfoolery
        return False #event.get_condition() < self.app.get_gamestate().get_game_time()

    def pause_timers(self):
        for alarm in self.prefab_timers.values():
            alarm.pauseAlarm()

    def unpause_timers(self):
        for alarm in self.prefab_timers.values():
            alarm.unpauseAlarm()

    def _update(self):
        for alarm_name, alarm in self.prefab_timers.items():
            alarm.checkTimeout(self.app.dt)

    def _execute_event(self, event:EnvActionEvent):
        match event.atype:
            case self.action_type.ACTION_ENV_SPAWN:
                try:
                    # get env spawnable params
                    spawnable_name = event.get_param("spawnable")
                    spawnable_layer = event.get_param("layer")
                    spawnable_rotation = event.get_param("rotation_initial")
                    """ spawnable_pos = event.get_param("position") """ # for a forced one

                    # get prefab from params
                    prefab = self.get_prefab(spawnable_name)

                    # create object from prefab
                    spawnable = prefab.create_spawnable(
                        (
                            random.uniform((WIDTH - GAME_WINDOW_SIZE[0]) / 2, WIDTH - ((WIDTH - GAME_WINDOW_SIZE[0]) / 2)), # this feels stupid?
                            -2 * prefab.spawnableSize * prefab.spawnableSizeMult[1] if prefab.spawnableSpeed[1] > 0 else 2 * prefab.spawnableSize * prefab.spawnableSizeMult[1]
                        ),
                        spawnable_layer,
                        random.uniform(-spawnable_rotation, spawnable_rotation)
                    )

                    # add object into game (spawn)
                    self.app.get_gamestate().spawn_env_object(
                        spawnable
                    )

                except Exception as e:
                    print(f"{__name__}: couldn't spawn environment object. Error:\n{e}")
