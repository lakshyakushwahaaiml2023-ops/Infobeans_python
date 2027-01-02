from body import Body
from constants import STAR_RADIUS

class Star(Body):
    def __init__(self, name="Sun", mass=1000, pos=(0.0, 0.0), radius=STAR_RADIUS):
        super().__init__(name, mass, list(pos))
        self._radius = radius

    @property
    def name(self):
        return self._name

    @property
    def mass(self):
        return self._mass

    @property
    def pos(self):
        return self._pos

    @property
    def radius(self):
        return self._radius

    def to_dict(self):
        return {
            "name": self._name,
            "mass": self._mass,
            "pos": self._pos,
            "radius": self._radius,
        }

    def __str__(self):
        return f"Star {self._name} (mass={self._mass}, radius={self._radius}) at ({self._pos[0]:.2f}, {self._pos[1]:.2f})"