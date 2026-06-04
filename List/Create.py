def display_cart(cart):
    if not isinstance(cart, list):
        print("Invalid cart")
        return
    if len(cart) == 0:
        print("Cart is empty")
        return
    print("Cart Contents:", cart)


cart = [100, 250, 75]
display_cart()