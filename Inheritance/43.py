'''43. Railway Reservation System

Classes:

Passenger
Ticket
Train

Add booking logic.
'''


class Passenger:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name


class Train:
    def __init__(self, number, name, source, destination, seats):
        self.__number = number
        self.__name = name
        self.__source = source
        self.__destination = destination
        self.__available_seats = seats

    def get_number(self):
        return self.__number

    def get_available_seats(self):
        return self.__available_seats

    def reserve_seat(self):
        if self.__available_seats < 1:
            return False
        self.__available_seats -= 1
        return True

    def cancel_seat(self):
        self.__available_seats += 1

    def display(self):
        print(f"Train {self.__number} | {self.__name} | {self.__source} -> {self.__destination} | Seats: {self.__available_seats}")


class Ticket:
    def __init__(self, pnr, passenger, train, seat_number):
        self.__pnr = pnr
        self.__passenger = passenger
        self.__train = train
        self.__seat_number = seat_number

    def display(self):
        print(f"PNR: {self.__pnr} | Passenger: {self.__passenger.get_name()} | Train: {self.__train.get_number()} | Seat: {self.__seat_number}")

    def get_train(self):
        return self.__train


class RailwayReservationSystem:
    def __init__(self):
        self.__trains = {}
        self.__tickets = {}

    def add_train(self, train):
        self.__trains[train.get_number()] = train

    def view_trains(self):
        for train in self.__trains.values():
            train.display()

    def book_ticket(self, train_number, passenger):
        train = self.__trains.get(train_number)
        if train is None:
            print("Train not found.")
            return
        if not train.reserve_seat():
            print("No seats available.")
            return

        pnr = 500000 + len(self.__tickets) + 1
        seat_number = len(self.__tickets) + 1
        ticket = Ticket(pnr, passenger, train, seat_number)
        self.__tickets[pnr] = ticket
        print("Ticket booked successfully.")
        ticket.display()

    def cancel_ticket(self, pnr):
        ticket = self.__tickets.pop(pnr, None)
        if ticket is None:
            print("Ticket not found.")
            return
        ticket.get_train().cancel_seat()
        print(f"Ticket {pnr} cancelled.")


railway = RailwayReservationSystem()
railway.add_train(Train("12345", "Rajdhani Express", "Delhi", "Mumbai", 3))
railway.view_trains()
print()
railway.book_ticket("12345", Passenger("Lakshya", 21))
railway.view_trains()
