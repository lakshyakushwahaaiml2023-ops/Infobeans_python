from solar_system import SolarSystem

def read_planet_input(system):
    try:
        name = input("Planet name: ")
        dist = float(input("Distance from star (20-400): "))
        mass = float(input("Mass: "))
        factor = float(input("Speed factor (1 = circular, try 0.7 or 1.3): "))
        system.add_planet(name, dist, mass, factor)
        print(name.strip(), "added!")
    except ValueError as e:
        print("Invalid input:", e)

def main():
    system = SolarSystem()
    defaults = [("Mercury", 60, 1), ("Earth", 120, 1), ("Mars", 200, 1)]
    for name, dist, mass in defaults:
        system.add_planet(name, dist, mass)
    system.start_display()

    try:
        while True:
            print("\n1. Add Planet\n2. Show\n3. Save\n4. Load\n5. Exit")
            choice = input("Choice: ").strip()
            if choice == "1":
                read_planet_input(system)
            elif choice == "2": system.show()
            elif choice == "3": system.save()
            elif choice == "4": system.load()
            elif choice == "5": break
            else: print("PLease enter 1 - 5...")
    except (KeyboardInterrupt, EOFError) as e:
        print("\nInterrupted...")
    finally:
        system.stop_all()
        print("Simulation stopped....")

if __name__ == "__main__":
    main()

                