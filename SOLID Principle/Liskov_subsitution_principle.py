
# Parent Class
class Payment:

    def pay(self, amount):
        raise NotImplementedError


# Child Class 1
class CreditCard(Payment):

    def pay(self, amount):
        print("Paid", amount, "using Credit Card")


# Child Class 2
class JazzCash(Payment):

    def pay(self, amount):
        print("Paid", amount, "using JazzCash")


# Child Class 3
class EasyPaisa(Payment):

    def pay(self, amount):
        print("Paid", amount, "using EasyPaisa")


# Shopping Cart
class ShoppingCart:

    def __init__(self):
        self.total = 5000

    def checkout(self, payment_method):
        payment_method.pay(self.total)


# Main Program

cart = ShoppingCart()

# Credit Card Payment
payment1 = CreditCard()
cart.checkout(payment1)

# JazzCash Payment
payment2 = JazzCash()
cart.checkout(payment2)

# EasyPaisa Payment
payment3 = EasyPaisa()
cart.checkout(payment3)
