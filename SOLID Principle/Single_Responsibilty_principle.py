
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        return sum(product.price for product in self.products)


class InvoicePrint:
    def print_invoice(self, cart):
        print("\n------ INVOICE ------")

        for product in cart.products:
            print(product.name, ":", product.price)

        print("Total:", cart.calculate_total())


class SaveToDB:
    def save(self, cart):
        print("\nSaving data to database...")

        for product in cart.products:
            print("Saved:", product.name, product.price)

        print("Data saved successfully!")


# Creating objects
p1 = Product("Laptop", 80000)
p2 = Product("Mouse", 2000)
p3 = Product("Keyboard", 3000)

# Shopping Cart
cart = ShoppingCart()

cart.add_product(p1)
cart.add_product(p2)
cart.add_product(p3)

# Composition: Using other objects
invoice = InvoicePrint()
database = SaveToDB()

# Printing invoice
invoice.print_invoice(cart)

# Saving data
database.save(cart)
