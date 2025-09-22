from effect import OFF, Effect


class Off(Effect):
    
    def __init__(self, owner):
        super().__init__(owner)
        
    def process(self, np, n, brightness):
    
        for i in range(0, n):
            np[i] = OFF
        
        self.finish()

