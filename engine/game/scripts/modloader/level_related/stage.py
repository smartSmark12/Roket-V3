from game.scripts.modloader.environment_related.environment import Environment
from game.scripts.modloader.roket_spawnable_related.spawnable_object import SpawnableObject

class Stage:
    def __init__(self, appInstance, name:str, changeText:str, environment:Environment, randomSpawnables, randomShipActions, forcedSpawnables, forcedShipActions, forcedUnlocks, forcedDialogues, ):
        self.app                    = appInstance
        self.name                   = name
        self.changeText             = changeText
        self.environment            = environment
        self.randomSpawnables       = randomSpawnables
        self.randomShipActions      = randomShipActions
        self.forcedSpawnables       = forcedSpawnables
        self.forcedShipActions      = forcedShipActions
        self.forcedUnlocks          = forcedUnlocks
        self.forcedDialogues        = forcedDialogues

    def get_environment(self) -> Environment:
        return self.app.modloader.get_environments().get(self.environment)