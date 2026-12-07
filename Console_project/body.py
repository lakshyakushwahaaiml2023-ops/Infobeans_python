class Body:
    def __init__(self, name, mass, pos):
        self._name = name
        self._pos = pos
        self._mass = mass

    def __str__(self):
        return f"{self._name} at ({self._pos[0]:.2f}, {self._pos[1]:.2f})"
