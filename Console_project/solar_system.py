from star import *
import threading
from customErrors import *
from constants import *
import time
import math
from planet import Planet
import json

class SolarSystem:
    def __init__(self):
        self.__star = Star()
        self.__planets = {}
        self.__used_names = set()
        self.__messages = []
        self.__threads = []
        self.__lock = threading.Lock()
        self.__stop_event = threading.Event()

    def _worker(self, name):
        
        while not self.__stop_event.wait(0.05):
            with self.__lock:
                planet = self.__planets.get(name)
                if planet is None: return

                try:
                    planet.step()
                except SimulationError as e:
                    self.__messages.append(str(e))
                    del self.__planets[name]
                    self.__used_names.discard(name)
                    return

    def _start_thread(self, name):
        t = threading.Thread(target = self._worker, args = (name, ), daemon= True)
        self.__threads.append(t)
        t.start()

    def _display_worker(self):

        while not self.__stop_event.wait(2):
            with self.__lock:
                snapshot = [(n, round(p.get_pos[0], 1), round(p.get_pos[1], 1)) for n, p in self.__planets.items()]
                msgs = self.__messages[:]
                self.__messages.clear()

            for m in msgs:
                print("\n...Warning: ", m)
            if snapshot:
                print("\n...Positions...")
                for name, x, y in snapshot:
                    print(f"{name}: ({x}, {y})")

            try:
                with open(LOG_FILE, "a") as f:
                    for name, x, y in snapshot:
                        f.write(f"{time.strftime("%H:%M:%S")}, {name}, {x}, {y} \n")
            except OSError as e:
                print("Write operation failed...", e)


    def start_display(self):
        t = threading.Thread(target = self._display_worker, daemon= True)
        self.__threads.append(t)
        t.start()

    def stop_all(self):
        self.__stop_event.set()
        for t in self.__threads:
            t.join()
        self.__threads.clear()
        self.__stop_event = threading.Event()

    def add_planet(self, name, dist, mass, factor=1.0):
        name = name.strip()
        if name == "":
            raise ValueError("Name cannot be empty")
        if not (20 <= dist <= 400):
            raise ValueError("Distance must be between 20 and 400")
        if mass <= 0 or factor <= 0:
            raise ValueError("Mass and speed factor must be positive")

        speed = math.sqrt(G_M / dist)              # circular-orbit speed
        with self.__lock:
            if name in self.__used_names:
                raise ValueError("Name already used")
            self.__planets[name] = Planet(name, mass, [dist, 0.0], [0.0, speed * factor])
            self.__used_names.add(name)
        self._start_thread(name)

    def show(self):
        with self.__lock:
            print("\nStar:", self.__star)
            if not self.__planets:
                print("No planets.")
            for p in self.__planets.values():
                print(p)

    def save(self):
        try:
            with self.__lock:
                data = {n: p.to_dict() for n, p in self.__planets.items()}
            with open(STATE_FILE, "w") as f:
                json.dump(data, f, indent=2)
            print("Saved to", STATE_FILE)
        except OSError as e:
            print("Save failed:", e)

    def load(self):
        try:
            with open(STATE_FILE, "r") as f:
                data = json.load(f)
            new_planets = {n: Planet.from_dict(n, d) for n, d in data.items()}
        except FileNotFoundError:
            print("No saved file found.")
            return
        except json.JSONDecodeError:
            print("Save file is corrupted.")
            return
        except (KeyError, TypeError, ValueError, AttributeError, IndexError):
            print("Save file has invalid data.")
            return
        except OSError as e:
            print("Could not read file:", e)
            return

        self.stop_all()                            # stop old threads first
        with self.__lock:
            self.__planets = new_planets
            self.__used_names = set(new_planets.keys())
            self.__messages.clear()
        self.start_display()
        for name in new_planets:
            self._start_thread(name)
        print("Loaded", len(new_planets), "planets.")

    