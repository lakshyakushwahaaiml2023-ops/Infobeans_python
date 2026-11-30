'''42. E-Commerce Order Processing

Implement:

products
orders
payment methods
delivery system'''

from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CardPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount:.2f} Rs by card.")


class CashOnDelivery(Payment):
    def pay(self, amount):
        print(f"Payment of {amount:.2f} Rs will be collected on delivery.")


class Delivery(ABC):
    @abstractmethod
    def get_charge(self):
        pass


class StandardDelivery(Delivery):
    def get_charge(self):
        return 50


class ExpressDelivery(Delivery):
    def get_charge(self):
        return 120


class Product:
    def __init__(self, pid, pname, cat, price):
        self.__pid = pid
        self.__pname = pname
        self.__cat = cat
        self.__price = price

    def get_id(self):
        return self.__pid

    def get_name(self):
        return self.__pname

    def get_price(self):
        return self.__price

    def __str__(self):
        return f"{self.__pid} | {self.__pname} | {self.__cat} | {self.__price} Rs"


class Order:
    def __init__(self, order_id, product, quantity, payment, delivery):
        self.__order_id = order_id
        self.__product = product
        self.__quantity = quantity
        self.__payment = payment
        self.__delivery = delivery
        self.__total = (product.get_price() * quantity) + delivery.get_charge()

    def process(self):
        print(f"Order {self.__order_id}: {self.__product.get_name()} x {self.__quantity}")
        print(f"Total payable: {self.__total:.2f} Rs")
        self.__payment.pay(self.__total)


class EMS:
    def __init__(self):
        self.__products = {}
        self.__orders = []

    def add_product(self, pid, pname, cat, price):
        if pid in self.__products:
            print("Product ID already in database...")
        else:
            self.__products[pid] = Product(pid, pname, cat, price)
            print("Product added...")

    def view_product(self):
        print("\n---Product List---")
        for product in self.__products.values():
            print(product)
        print("=" * 60)

    def order_item(self, pid, quantity=1, payment=None, delivery=None):
        if pid not in self.__products:
            print("There is no product with given Product ID...")
            return
        if quantity < 1:
            print("Quantity must be at least 1...")
            return

        payment = payment or CashOnDelivery()
        delivery = delivery or StandardDelivery()
        order = Order(len(self.__orders) + 1001, self.__products[pid], quantity, payment, delivery)
        self.__orders.append(order)
        order.process()


e = EMS()
e.add_product(101, "Laptop", "Electronics", 55000)
e.add_product(102, "Headphones", "Accessories", 2500)
print()
e.view_product()
e.order_item(101, 1, CardPayment(), ExpressDelivery())
