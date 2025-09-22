from random import randint
import json
from neopixel import NeoPixel
from machine import Pin
from effects import Sparkle, Solid, Rainbow, Stack, Bounce, Block, Off
import asyncio


N_PIXELS = 180


OFF = (0, 0, 0, 0)
WHITE = (0, 0, 0, 255)

class EffectsManager:
    
    def __init__(self):
        self._np = np = NeoPixel(Pin(1), N_PIXELS, bpp=4)
        self._n = N_PIXELS
        self._brightness = 0.1
        self._effects_map =  { 
            e.__class__.__name__: e for e in
            [Off(self), Sparkle(self), Solid(self), Rainbow(self), Stack(self), Bounce(self), Block(self)]
        }
        self._current_effect = self._effects_map[next(iter(self._effects_map))]
        
    async def run(self):
        while True:
            self._current_effect.process(self._np, self._n, self._brightness)
            await asyncio.sleep(self._current_effect.interval)
        
    @property
    def n_pixels(self):
        return self._n
        
    def finish(self):
        self._np.write()

    @property
    def brightness(self):
        return self._brightness


####################
#
# WebApp API
#  
####################

    def get_brightness(self):
        return f"{self._brightness}"
    
    def set_brightness(self, b):
        self._brightness = float(b)
        
    def get_effects(self):
        return json.dumps(list(self._effects_map.keys()))

    def get_current_effect(self):
        return self._current_effect.__class__.__name__
    
    def set_current_effect(self, e):
        print(f"Setting current_effect to: {e}")
        if e in self._effects_map:
            self._current_effect = self._effects_map[e]
            return
        return "Invalid effect"

    def get_settings(self):
        return self._current_effect.settings
    
    def set_setting(self, setting):
        return "Implement Me"