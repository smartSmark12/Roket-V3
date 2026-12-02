import pygame as pg

from game.scripts.modloader.level_related.stage import Stage

class Level:
    def __init__(self, appInstance, name:str, displayName:str, icon:pg.Surface, importance:int, stages:list[Stage], requirements:dict, allowedShips:list[str], disallowedShips:list[str]):
        self.app                = appInstance
        self.name               = name
        self.displayName        = displayName
        self.icon               = icon if icon != "" else self.app.sprites["level_icon_default"] # fallback if no icon is specified
        self.importance         = importance
        self.stages             = stages
        self.requirements       = requirements
        self.allowedShips       = allowedShips
        self.disallowedShips    = disallowedShips

        self.active_stage_index = 0

        self._load_icon()

    def _load_icon(self):
        # integrated error handling
        icon = self.icon = self.app.sprite_handler.load_sprite("_level_icon_"+self.name, self.icon, (100, 100), "c", False)

        if icon is None:
            self.icon = self.app.sprites["level_icon_default"]
            print(f"failed to load icon for level {self.displayName} ({self.name})")

    def get_active_stage(self) -> Stage:
        return self.stages[self.active_stage_index]

    def next_stage(self) -> None:
        self.active_stage_index += 1

        if self.active_stage_index > len(self.stages) - 1:
            print(f"{__name__}: already at the final stage of level {self.displayName} ({self.name})")