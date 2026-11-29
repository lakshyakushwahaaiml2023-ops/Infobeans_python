'''48. Inventory Management System

Features:

stock
suppliers
billing'''


class Supplier:
    def __init__(self, supplier_id, name, phone):
        self.supplier_id = supplier_id
        self.name = name
        self.phone = phone

    def display(self):
        print(f"{self.supplier_id} | {self.name} | Phone: {self.phone}")


class InventoryItem:
    def __init__(self, item_id, name, price, stock, supplier):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.stock = stock
        self.supplier = supplier

    def restock(self, quantity):
        if quantity > 0:
            self.stock += quantity

    def sell(self, quantity):
        if quantity < 1 or quantity > self.stock:
            return False
        self.stock -= quantity
        return True

    def display(self):
        print(f"{self.item_id} | {self.name} | Stock: {self.stock} | Price: {self.price:.2f} Rs")


class Bill:
    def __init__(self, bill_number, item, quantity):
        self.bill_number = bill_number
        self.item = item
        self.quantity = quantity
        self.total = item.price * quantity

    def display(self):
        print(f"Bill {self.bill_number}: {self.item.name} x {self.quantity}")
        print(f"Total: {self.total:.2f} Rs")


class InventoryManagementSystem:
    def __init__(self):
        self.__items = {}
        self.__suppliers = {}
        self.__bills = []

    def add_supplier(self, supplier):
        self.__suppliers[supplier.supplier_id] = supplier

    def add_item(self, item):
        self.__items[item.item_id] = item

    def sell_item(self, item_id, quantity):
        item = self.__items.get(item_id)
        if item is None:
            print("Item not found.")
            return
        if not item.sell(quantity):
            print("Insufficient stock or invalid quantity.")
            return

        bill = Bill(len(self.__bills) + 1, item, quantity)
        self.__bills.append(bill)
        bill.display()

    def display_inventory(self):
        print("--- Inventory ---")
        for item in self.__items.values():
            item.display()

    def display_suppliers(self):
        print("--- Suppliers ---")
        for supplier in self.__suppliers.values():
            supplier.display()


inventory = InventoryManagementSystem()
supplier = Supplier("S001", "Tech Suppliers", "9876543210")
inventory.add_supplier(supplier)
inventory.add_item(InventoryItem("I001", "Laptop", 55000, 10, supplier))
inventory.add_item(InventoryItem("I002", "Mouse", 800, 50, supplier))
inventory.display_inventory()
print()
inventory.sell_item("I001", 2)
inventory.display_suppliers()
