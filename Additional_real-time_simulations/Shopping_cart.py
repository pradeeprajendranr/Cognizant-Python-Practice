import math

class CartItem:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def item_total(self):
        return self.price * self.quantity


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, item_name):
        self.items = [
            item for item in self.items
            if item.name != item_name
        ]

    def calculate_total(self):
        total = sum(item.item_total() for item in self.items)
        return total

    def print_receipt(self):
        print("SHOPPING RECEIPT")
        print("-" * 30)

        for item in self.items:
            print(
                f"{item.name} "
                f"({item.quantity} x ₹{item.price}) "
                f"= ₹{item.item_total()}"
            )

        subtotal = self.calculate_total()
        gst = subtotal * 0.18
        final_total = subtotal + gst

        print("-" * 30)
        print(f"Subtotal : ₹{subtotal:.2f}")
        print(f"GST (18%): ₹{gst:.2f}")
        print(f"Total    : ₹{final_total:.2f}")


cart = ShoppingCart()

cart.add_item(CartItem("Laptop", 50000, 1))
cart.add_item(CartItem("Mouse", 500, 2))
cart.add_item(CartItem("Keyboard", 1000, 1))

# Remove an item
cart.remove_item("Mouse")

cart.print_receipt()