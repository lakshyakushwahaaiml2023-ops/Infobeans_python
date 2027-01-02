from solar_system import SolarSystem


def read_planet_input(system):
    try:
        name = input("Planet name: ")
        dist = float(input("Distance from star (20-400): "))
        mass = float(input("Mass: "))
        factor = float(input("Speed factor (1 = circular, try 0.7 or 1.3): "))
        system.add_planet(name, dist, mass, factor)
        print(name.strip(), "added! Trajectory table created in MySQL.")
    except ValueError as e:
        print("Invalid input:", e)


def read_star_input(system):
    try:
        name = input("Star name: ")
        mass = float(input("Mass: "))
        x = float(input("X position (default 0): ") or 0)
        y = float(input("Y position (default 0): ") or 0)
        radius = float(input("Radius (default 10): ") or 10)
        system.add_star(name, mass, x, y, radius)
        print(name.strip(), "saved to stars table in MySQL!")
    except ValueError as e:
        print("Invalid input:", e)


def read_trajectory_input(system):
    try:
        name = input("Planet name: ").strip()
        if not name:
            print("Planet name cannot be empty.")
            return
        raw_limit = input("How many latest points to show (default 10): ").strip()
        limit = int(raw_limit) if raw_limit else 10
        if limit <= 0:
            raise ValueError("Limit must be positive")
        system.show_trajectory_db(name, limit)
    except ValueError as e:
        print("Invalid input:", e)


def main():
    system = SolarSystem()
    defaults = [("Mercury", 60, 1), ("Earth", 120, 1), ("Mars", 200, 1)]
    for name, dist, mass in defaults:
        system.add_planet(name, dist, mass)
    system.start_db_logger()

    try:
        while True:
            for msg in system.pop_warnings():
                print("\nWarning:", msg)

            print(
                "\n1. Add Planet\n"
                "2. Add Star\n"
                "3. Show Solar System\n"
                "4. Show Saved Stars (DB)\n"
                "5. Show Planet Trajectory (DB)\n"
                "6. Exit"
            )
            choice = input("Choice: ").strip()
            if choice == "1":
                read_planet_input(system)
            elif choice == "2":
                read_star_input(system)
            elif choice == "3":
                system.show()
            elif choice == "4":
                system.show_stars_db()
            elif choice == "5":
                read_trajectory_input(system)
            elif choice == "6":
                break
            else:
                print("Please enter 1 - 6...")
    except (KeyboardInterrupt, EOFError):
        print("\nInterrupted...")
    finally:
        system.close()
        print("Simulation stopped....")


if __name__ == "__main__":
    main()
