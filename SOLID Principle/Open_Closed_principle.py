
from abc import ABC, abstractmethod


# Product Class
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


# Shopping Cart Class
class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        return sum(product.price for product in self.products)


# Payment Interface
class PaymentMethod(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


# Credit Card Payment
class CreditCard(PaymentMethod):

    def pay(self, amount):
        print("Paid", amount, "using Credit Card")


# JazzCash Payment
class JazzCash(PaymentMethod):

    def pay(self, amount):
        print("Paid", amount, "using JazzCash")


# EasyPaisa Payment
class EasyPaisa(PaymentMethod):

    def pay(self, amount):
        print("Paid", amount, "using EasyPaisa")


# Invoice Class
class InvoicePrint:
    def print_invoice(self, cart):
        print("\n------ INVOICE ------")

        for product in cart.products:
            print(product.name, ":", product.price)

        print("Total:", cart.calculate_total())


# Database Class
class SaveToDB:
    def save(self, cart):
        print("\nSaving data to database...")

        for product in cart.products:
            print("Saved:", product.name, product.price)

        print("Data saved successfully!")


# Main Program

p1 = Product("Laptop", 80000)
p2 = Product("Mouse", 2000)

cart = ShoppingCart()

cart.add_product(p1)
cart.add_product(p2)

# Payment
payment = JazzCash()
payment.pay(cart.calculate_total())

# Invoice
invoice = InvoicePrint()
invoice.print_invoice(cart)

# Save Data
database = SaveToDB()
database.save(cart)
