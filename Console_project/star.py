from body import Body

class Star(Body):
    def __init__(self, name = "Sun", mass = 1000):
        super().__init__(name, mass, (0, 0))