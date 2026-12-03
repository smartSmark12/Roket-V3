#from sys import getsizeof

from pygame import Rect

from vuilib.vui_flatpane import flatpane
from scripts.vanimlib.val_animatedTexture import AnimatedTexture

class EnvSpawnable: # a star or a planet (rotating, sprites, position)
    def __init__(self, appInstance, sprites:flatpane, animationLength:float, speed:tuple[float, float], size:float, sizeMultiplier:tuple[float, float], rotationInitial:float, rotationSpeed:float, rotationSpeedMultiplier:tuple[float, float], spawnPos:tuple[float, float], renderLayer:int):
        self.app            = appInstance
        self.animatedSprite = AnimatedTexture(sprites.sprite_list, animationLength)
        self.speed          = speed
        self.size           = size
        self.sizeMult       = sizeMultiplier
        self.rotation       = rotationInitial
        self.rotSpeed       = rotationSpeed
        self.rotMult        = rotationSpeedMultiplier

        self.pos = spawnPos
        self.renderLayer = renderLayer

        #self._useRotationCache = getsizeof(self.animatedSprite.get_current_frame()) < 524,288 # 0.5 MB size limit

    def update(self):
        self._update()

        # move
        self.pos = (
            self.pos[0] + self.speed[0] * self.app.dt,
            self.pos[1] + self.speed[1] * self.app.dt
        )

        self._update_sprite()

        # rotate haha
        self.rotation += self.rotSpeed * self.rotMult * self.app.dt

    def _update(self): # for custom update idk?
        pass

    def _update_sprite(self):
        self.animatedSprite.update_active_frame(self.app.dt)

        self.sprite = self.app.sprite_handler.cached_real_scale_sprite(
            self.animatedSprite.get_current_frame(),
            (round(self.size * self.sizeMult, 2), round(self.size * self.sizeMult, 2))
        )

    def render(self):
        sprite = self.app.sprite_handler.rotate(
                        self.sprite,
                        self.rotation
                    )
        
        self.app.draw(
            "sprite",
            self.renderLayer,
            {
                "sprite":sprite,
                "rect":Rect(
                    self.app.to_scale((self.pos[0] - sprite.width / 2, self.pos[1] - sprite.height / 2)),
                    (0,0)
                )
            }
        )