from effect import Effect, WHITE, OFF, pick_color
from random import choice


class Bounce(Effect):
    
    def __init__(self, owner):
        super().__init__(owner)
        self._index = 0
        self._size = 4
        self._dir = 1
        self._color = pick_color()
    
    def process(self, np, n, brightness):    
            
        for i in range(0, n):
            np[i] = self.apply_brightness(self._color) if i >= self._index and i <= self._index + self._size else OFF
            
        self._index += self._dir
        if self._dir > 0 and self._index == n:
            self._dir = -1
            self._color = pick_color()
        if self._dir < 0 and self._index == 0:
            self._color = pick_color()
            self._dir = 1            

        self.finish()


