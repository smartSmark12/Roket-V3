import random

from vuilib.vui_flatpane import flatpane
from game.scripts.modloader.environment_related.environment_spawnable import EnvSpawnable

class EnvSpawnablePrefab: # a star or a planet (rotating, sprites, position)
   def __init__(self, appInstance, name:str, sprites:flatpane, animationLength:float, speed:tuple[float, float], size:float, sizeMultiplierMinMax:tuple[float, float], rotationInitial:float, rotationSpeed:float, rotationSpeedMultiplierMinMax:tuple[float, float], params:dict[str, any]):
      self.app                    = appInstance
      self.spawnableName          = name
      self.spawnableSprites       = sprites
      self.spawnableAnimlength    = animationLength
      self.spawnableSpeed         = speed
      self.spawnableSize          = size
      self.spawnableSizeMult      = sizeMultiplierMinMax
      self.spawnableRotInitial    = rotationInitial
      self.spawnableRotSpeed      = rotationSpeed
      self.spawnableRotMult       = rotationSpeedMultiplierMinMax
      self.spawnanleParams        = params

   def create_spawnable(self, spawnPos:tuple, layer:int, rotation:float|None=None):
      spawnable = EnvSpawnable(
         self.app,
         self.spawnableSprites,
         self.spawnableAnimlength,
         self.spawnableSpeed,
         self.spawnableSize,
         random.uniform(self.spawnableSizeMult[0], self.spawnableSizeMult[1]),
         random.uniform(-self.spawnableRotInitial, self.spawnableRotInitial) if rotation is None else rotation,
         self.spawnableRotSpeed,
         random.uniform(self.spawnableRotMult[0], self.spawnableRotMult[1]),
         spawnPos,
         layer
      )

      return spawnable