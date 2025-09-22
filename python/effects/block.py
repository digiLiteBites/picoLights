from effect import Effect, OFF, pick_color
from random import randint


STATE_FILL = "fill"
STATE_DRAIN = "drain"
STATE_FREEZE1 = "freeze1"
STATE_FREEZE2 = "freeze2"

class Block(Effect):
    
    def __init__(self, owner):
        super().__init__(owner, frame_rate=1)
        self._n_blocks = 10
        self._block_size = owner.n_pixels / self._n_blocks
        self._state = STATE_FILL
        self._buf = [OFF] * self._n_blocks
        

    def process(self, np, n, brightness):

        if self._state == STATE_FILL:
            while True:
                index = randint(0, self._n_blocks - 1)
                if self._buf[index] is OFF:
                    self._buf[index] = pick_color()
                    break
            if self._buf.count(OFF) == 0:
                self._state = STATE_FREEZE1

        elif self._state == STATE_FREEZE1:
            self._state = STATE_DRAIN

        elif self._state == STATE_DRAIN:
            while True:
                index = randint(0, self._n_blocks - 1)
                if self._buf[index] is not OFF:
                    self._buf[index] = OFF
                    break   
            if self._buf.count(OFF) == self._n_blocks:
                self._state = STATE_FREEZE2

        elif self._state == STATE_FREEZE2:
            self._state = STATE_FILL
         
            
        for i in range(0, n):
            np[i] = self.apply_brightness(self._buf[int(i / self._block_size)])
            
          
        self.finish()

