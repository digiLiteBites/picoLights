from effect import Effect, WHITE, OFF, ALL, BLUE

class Solid(Effect):
    
    def __init__(self, owner):
        super().__init__(owner)
        
    def process(self, np, n, brightness):
        
        color = BLUE
                
        for i in range(0, n):
            np[i] = self.apply_brightness(color)
        
        self.finish()
