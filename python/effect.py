from random import choice

OFF = (0, 0, 0, 0)
WHITE = (0, 0, 0, 255)
ALL = (255, 255, 255, 255)
RED = (255, 0, 0, 0)
GREEN = (0, 255, 0, 0)
BLUE = (0, 0, 255, 0)


COLORS = [
    RED,
    GREEN,
    BLUE,
    (127, 127, 0, 0),
    (0, 127, 127, 0),
    (127, 0, 127, 0),
    WHITE,
]

class Effect:
    
    options_dict = {}
    
    def __init__(self, owner, frame_rate=1000):
        self._framerate=frame_rate
        self._owner = owner
        self._settings = {
            "test": 123
        }

    @property
    def interval(self):
        return 1.0 / self._framerate    
        
    def process(self, np, n, brightness):
        '''
        Override this to implement the effect
        '''
        self.finish(np)
    
    def finish(self):
        self._owner.finish()
    
        
    @property
    def settings(self):
        return self._settings

    def apply_brightness(self, color):
        r, g, b, w = color
        return (int(r * self._owner.brightness), int(g * self._owner.brightness), int(b * self._owner.brightness), int(w * self._owner.brightness))


def pick_color():
        return choice(COLORS)


