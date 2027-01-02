class SimulationError(Exception):
    pass

class CollisionError(SimulationError):
    pass

class OutOfBoundsError(SimulationError):
    pass

class DatabaseError(SimulationError):
    pass