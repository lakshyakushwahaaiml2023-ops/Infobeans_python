from body import Body
import math
from customErrors import *
from constants import *

class Planet(Body):
    def __init__(self, name, mass, pos, vel):
        super().__init__(name, mass, pos)
        self.__vel = vel

    def distance(self):
        return math.sqrt(self._pos[0] ** 2 + self._pos[1] ** 2)

    def step(self):
        r = self.distance()
        if r < STAR_RADIUS:
            raise CollisionError(f"{self._name} crashed into the star...")

        if r > MAX_DIST:
            raise OutOfBoundsError(f"{self._name} escaped the solar system...")

        acc = G_M / (r ** 2)
        self.__vel[0] += -acc * self._pos[0] / r * DT
        self.__vel[1] += -acc * self._pos[1] / r * DT
        self._pos[0] += self.__vel[0] * DT
        self._pos[1] += self.__vel[1] * DT

    def to_dict(self):
        return {
            "mass": self._mass,
            "pos": self._pos,
            "vel" : self.__vel
        }

    @classmethod
    def from_dict(cls, name, d):
        return cls(name, float(d["mass"]), 
                   [float(d["pos"][0]), float(d["pos"][1])],
                   [float(d["vel"][0]), float(d["vel"][1])])


    @property
    def get_pos(self):
        return self._pos