'''45. Food Ordering Application

Implement:

menu
orders
payment
discounts'''

from abc import ABC, abstractmethod


class MenuItem:
    def __init__(self, item_id, name, price):
        self.__item_id = item_id
        self.__name = name
        self.__price = price

    def get_id(self):
        return self.__item_id

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def display(self):
        print(f"{self.__item_id} | {self.__name} | {self.__price:.2f} Rs")


class Discount(ABC):
    @abstractmethod
    def apply(self, amount):
        pass


class PercentageDiscount(Discount):
    def __init__(self, percentage):
        self.percentage = percentage

    def apply(self, amount):
        return amount - (amount * self.percentage / 100)


class FixedDiscount(Discount):
    def __init__(self, amount):
        self.amount = amount

    def apply(self, amount):
        return max(0, amount - self.amount)


class Payment(ABC):
    @abstractmethod
    def process(self, amount):
        pass


class CashPayment(Payment):
    def process(self, amount):
        print(f"Cash payment received: {amount:.2f} Rs")


class UpiPayment(Payment):
    def process(self, amount):
        print(f"UPI payment successful: {amount:.2f} Rs")


class FoodOrder:
    def __init__(self, order_id, items, discount=None):
        self.order_id = order_id
        self.items = items
        self.discount = discount

    def calculate_total(self):
        total = sum(item.get_price() for item in self.items)
        return self.discount.apply(total) if self.discount else total

    def process(self, payment):
        print(f"Order {self.order_id}:")
        for item in self.items:
            print(f"- {item.get_name()} ({item.get_price():.2f} Rs)")
        total = self.calculate_total()
        print(f"Total: {total:.2f} Rs")
        payment.process(total)


class FoodOrderingApp:
    def __init__(self):
        self.__menu = {}
        self.__orders = []

    def add_menu_item(self, item):
        self.__menu[item.get_id()] = item

    def display_menu(self):
        print("--- Menu ---")
        for item in self.__menu.values():
            item.display()

    def place_order(self, item_ids, payment, discount=None):
        items = [self.__menu[item_id] for item_id in item_ids if item_id in self.__menu]
        if not items:
            print("No valid menu items selected.")
            return
        order = FoodOrder(len(self.__orders) + 1, items, discount)
        self.__orders.append(order)
        order.process(payment)


app = FoodOrderingApp()
app.add_menu_item(MenuItem(1, "Pizza", 350))
app.add_menu_item(MenuItem(2, "Burger", 180))
app.add_menu_item(MenuItem(3, "Cold Drink", 80))
app.display_menu()
print()
app.place_order([1, 3], UpiPayment(), PercentageDiscount(10))
