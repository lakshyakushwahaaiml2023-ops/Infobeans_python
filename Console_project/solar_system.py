import math
import threading
from constants import *
from customErrors import *
from database import DatabaseManager
from planet import Planet
from star import Star


class SolarSystem:
    def __init__(self, use_db=True):
        self.__star = Star()
        self.__stars = {self.__star.name: self.__star}
        self.__planets = {}
        self.__used_names = set()
        self.__messages = []
        self.__threads = []
        self.__lock = threading.Lock()
        self.__stop_event = threading.Event()
        self.__db = None

        if use_db:
            try:
                self.__db = DatabaseManager()
                self.__db.save_star(self.__star)
                print(f"Connected to MySQL database '{DB_NAME}'. Star '{self.__star.name}' saved.")
            except DatabaseError as e:
                print(f"Database disabled ({e}). Running in memory only.")

    def _worker(self, name):
        while not self.__stop_event.wait(0.05):
            with self.__lock:
                planet = self.__planets.get(name)
                if planet is None:
                    return

                try:
                    planet.step()
                except SimulationError as e:
                    self.__messages.append(str(e))
                    del self.__planets[name]
                    self.__used_names.discard(name)
                    return

    def _db_worker(self):
        """Log every active planet's trajectory row into MySQL every DB_LOG_INTERVAL seconds."""
        while not self.__stop_event.wait(DB_LOG_INTERVAL):
            if self.__db is None:
                continue

            with self.__lock:
                snapshot = list(self.__planets.values())
                star_name = self.__star.name

            for planet in snapshot:
                try:
                    self.__db.log_trajectory(planet, star_name)
                except DatabaseError as e:
                    with self.__lock:
                        self.__messages.append(str(e))

    def _start_thread(self, name):
        t = threading.Thread(target=self._worker, args=(name,), daemon=True)
        self.__threads.append(t)
        t.start()

    def start_db_logger(self):
        if self.__db is not None:
            t = threading.Thread(target=self._db_worker, daemon=True)
            self.__threads.append(t)
            t.start()

    def pop_warnings(self):
        with self.__lock:
            msgs = self.__messages[:]
            self.__messages.clear()
        return msgs

    def stop_all(self):
        self.__stop_event.set()
        for t in self.__threads:
            t.join()
        self.__threads.clear()
        self.__stop_event = threading.Event()

    def close(self):
        self.stop_all()
        if self.__db is not None:
            self.__db.close()

    def add_star(self, name, mass, x=0.0, y=0.0, radius=STAR_RADIUS):
        name = name.strip()
        if name == "":
            raise ValueError("Star name cannot be empty")
        if mass <= 0 or radius <= 0:
            raise ValueError("Mass and radius must be positive")

        star = Star(name, mass, (x, y), radius)
        with self.__lock:
            self.__stars[name] = star

        if self.__db is not None:
            try:
                self.__db.save_star(star)
            except DatabaseError as e:
                print("Warning:", e)

    def add_planet(self, name, dist, mass, factor=1.0):
        name = name.strip()
        if name == "":
            raise ValueError("Name cannot be empty")
        if not (20 <= dist <= 400):
            raise ValueError("Distance must be between 20 and 400")
        if mass <= 0 or factor <= 0:
            raise ValueError("Mass and speed factor must be positive")

        speed = math.sqrt(G_M / dist)  # circular-orbit speed
        planet = Planet(name, mass, [dist, 0.0], [0.0, speed * factor])
        with self.__lock:
            if name in self.__used_names:
                raise ValueError("Name already used")
            self.__planets[name] = planet
            self.__used_names.add(name)

        if self.__db is not None:
            try:
                self.__db.ensure_planet_table(name)
                self.__db.log_trajectory(planet, self.__star.name)
            except DatabaseError as e:
                print("Warning:", e)

        self._start_thread(name)

    def show(self):
        with self.__lock:
            print("\nStars:")
            for s in self.__stars.values():
                print(" ", s)
            print("\nPlanets:")
            if not self.__planets:
                print("  No planets.")
            for p in self.__planets.values():
                print(" ", p)

    def show_stars_db(self):
        if self.__db is None:
            print("Database is not connected.")
            return
        try:
            rows = self.__db.get_stars()
            print("\n--- Saved Stars (MySQL) ---")
            if not rows:
                print("No stars found.")
                return
            for row in rows:
                sid, name, mass, x, y, radius, created_at = row
                print(
                    f"[{sid}] {name} | mass={mass} | pos=({x:.1f}, {y:.1f}) "
                    f"| radius={radius} | created={created_at}"
                )
        except DatabaseError as e:
            print("Database error:", e)

    def show_trajectory_db(self, planet_name, limit=10):
        if self.__db is None:
            print("Database is not connected.")
            return
        try:
            table, rows = self.__db.get_planet_trajectory(planet_name, limit)
            print(f"\n--- Trajectory for {planet_name} (table: {table}) ---")
            if not rows:
                print("No trajectory records yet.")
                return
            for step_num, x, y, vx, vy, dist, star_name, recorded_at in rows:
                print(
                    f"step={step_num:<5} pos=({x:>7.2f}, {y:>7.2f}) "
                    f"vel=({vx:>6.2f}, {vy:>6.2f}) dist={dist:>6.2f} star={star_name} time={recorded_at}"
                )
        except (ValueError, DatabaseError) as e:
            print("Error:", e)
