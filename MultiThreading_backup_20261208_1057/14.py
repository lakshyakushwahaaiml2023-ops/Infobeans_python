'''Q14. Thread-safe ticket booking

Create a TicketBooking class.
- Total available tickets = 10.
- Create 20 customer threads.
- Each customer attempts to book one ticket.
- Only 10 customers should successfully book tickets.
Use Lock.'''

from threading import Thread,Lock

class TicketBooking:

    ticket = 10
    lock = Lock()
    def book_ticket(self):
        with TicketBooking.lock:
            if TicketBooking.ticket != 0:
                print("Ticket booked successfully.....")
                TicketBooking.ticket -= 1
            else:
                print("No seat available.....")


t = TicketBooking()
customer = [Thread(target = t.book_ticket) for _ in range(20)]

for i in customer:
    i.start()