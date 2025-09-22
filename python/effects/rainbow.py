from effect import Effect, WHITE, OFF
from random import randint
from time import ticks_ms
from math import sin, pi

TWO_PI = pi * 2

THIRD_TWO_PI = TWO_PI / 3
TWO_THIRD_TWO_PI = THIRD_TWO_PI * 2

class Rainbow(Effect):
    
    def __init__(self, owner):
        super().__init__(owner)
        
    def process(self, np, n, brightness):
        
        def get_sin_value(x):
            v = (sin(x) + 1) / 2 * 255
            return int(v * brightness)
    
        t = ticks_ms() * 0.004
        for i in range(0, n):
            x = (t + i * 0.2) % TWO_PI
            r = get_sin_value(x)
            g = get_sin_value(x + THIRD_TWO_PI)
            b = get_sin_value(x + TWO_THIRD_TWO_PI)
            np[i] = (r, g, b, 0)
        
        self.finish()
