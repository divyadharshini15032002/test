class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item_name, price, quantity=1):
        # Add item as a dictionary
        self.items.append({
            "name": item_name,
            "price": price,
            "quantity": quantity
        })

    def remove_item(self, item_name):
        # Remove all items with matching name
        self.items = [item for item in self.items if item["name"] != item_name]

    def calculate_total(self):
        # Calculate total = sum(price × quantity)
        return sum(item["price"] * item["quantity"] for item in self.items)

    def show_cart(self):
        if not self.items:
            print("Your cart is empty.")
            return

        print("Items in your cart:")
        for item in self.items:
            print(f"- {item['name']} (x{item['quantity']}): ${item['price'] * item['quantity']:.2f}")



cart = ShoppingCart()
cart.add_item("Apple", 1.5, 3)
cart.add_item("Banana", 0.5, 6)

print(cart.calculate_total())  
cart.show_cart()
