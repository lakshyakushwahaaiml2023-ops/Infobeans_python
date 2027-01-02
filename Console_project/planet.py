from body import Body
import math
from customErrors import *
from constants import *

class Planet(Body):
    def __init__(self, name, mass, pos, vel, step_count=0):
        super().__init__(name, mass, pos)
        self.__vel = vel
        self.__step_count = step_count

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
        self.__step_count += 1

    def to_dict(self):
        return {
            "mass": self._mass,
            "pos": self._pos,
            "vel": self.__vel,
            "step_count": self.__step_count,
        }

    @classmethod
    def from_dict(cls, name, d):
        return cls(
            name,
            float(d["mass"]),
            [float(d["pos"][0]), float(d["pos"][1])],
            [float(d["vel"][0]), float(d["vel"][1])],
            int(d.get("step_count", 0)),
        )

    @property
    def name(self):
        return self._name

    @property
    def mass(self):
        return self._mass

    @property
    def get_pos(self):
        return self._pos

    @property
    def get_vel(self):
        return self.__vel

    @property
    def step_count(self):
        return self.__step_count