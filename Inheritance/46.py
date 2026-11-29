'''46. Hotel Booking System

Implement:

room types
booking
pricing'''

from abc import ABC, abstractmethod


class Room(ABC):
    @abstractmethod
    def get_price_per_night(self):
        pass


class StandardRoom(Room):
    def get_price_per_night(self):
        return 2000


class DeluxeRoom(Room):
    def get_price_per_night(self):
        return 3500


class SuiteRoom(Room):
    def get_price_per_night(self):
        return 6000


class HotelBooking:
    def __init__(self, guest_name, room_number, room, nights):
        self.guest_name = guest_name
        self.room_number = room_number
        self.room = room
        self.nights = nights

    def calculate_total(self):
        return self.room.get_price_per_night() * self.nights

    def display(self):
        print(f"Guest: {self.guest_name} | Room: {self.room_number}")
        print(f"Nights: {self.nights} | Total: {self.calculate_total()} Rs")


class Hotel:
    def __init__(self, name):
        self.name = name
        self.__bookings = {}

    def book_room(self, guest_name, room_number, room, nights):
        if room_number in self.__bookings:
            print(f"Room {room_number} is already booked.")
            return
        if nights < 1:
            print("Number of nights must be at least 1.")
            return

        booking = HotelBooking(guest_name, room_number, room, nights)
        self.__bookings[room_number] = booking
        print(f"Booking confirmed at {self.name}.")
        booking.display()

    def cancel_booking(self, room_number):
        if room_number not in self.__bookings:
            print(f"No booking found for room {room_number}.")
            return
        self.__bookings.pop(room_number)
        print(f"Booking for room {room_number} cancelled.")


hotel = Hotel("Grand Palace")
hotel.book_room("Lakshya", "101", StandardRoom(), 2)
hotel.book_room("Diksha", "201", DeluxeRoom(), 3)
hotel.cancel_booking("101")
