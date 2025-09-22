from effect import Effect, WHITE, OFF, pick_color
from random import choice


class Stack(Effect):
    
    def __init__(self, owner):
        super().__init__(owner)
        self._fill = 0
        self._index = 0
        self._pixel_scale = 2
        self._buf = [None] * int(owner._n / self._pixel_scale)
        self._color = pick_color()
        
    def process(self, np, n, brightness):
    
        scaled_n = int(n / self._pixel_scale)

        to_fill = scaled_n - self._fill
            
        for i in range(0, to_fill):
            self._buf[i] = self._color if i == self._index else OFF
            
        if self._index == to_fill:
            if self._fill < scaled_n:
                self._fill += 1
                self._index = 0
                self._buf[scaled_n - self._fill] = self._color
                self._color = pick_color()
        else:
            self._index += 1
        
        #copy buf to np
        index = 0
        for i in range(0, scaled_n):
            v = self.apply_brightness(self._buf[i])
            for j in range(0, self._pixel_scale):
                np[index] = v
                index += 1
        self.finish()

