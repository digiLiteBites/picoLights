from effect import Effect, WHITE, OFF
from random import randint


class Sparkle(Effect):
    
    def __init__(self, owner):
        super().__init__(owner)
        self._buf = [0] * owner.n_pixels
        
    def process(self, np, n, brightness):
        brightness *= 255
        color = WHITE
                
        for i in range(0, n):
            v = self._buf[i] 
            if v == 0:
                v = 1 if randint(0, 10) > 9 else 0
            elif v > 0:
                if v >= brightness:
                    v = -v
                else:
                    v = v * 2
            elif v < 0:
                if v < -1:
                    v = v / 2
                else:
                    v = 0

            self._buf[i] = v
            if v < 0:
                v = -v
                
            np[i] = (0, 0, 0, int(v))

        self.finish()
