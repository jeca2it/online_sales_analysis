
from product import Product


class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def display_products(self):
        for product in self.products:
            product.display_info()
            print("--------------------")

    def calculate_inventory_value(self):
        total = 0

        for product in self.products:
            total += product.price * product.quantity

        return total

    def remove_product(self, product_name):
        for product in self.products:
            if product.name.lower() == product_name.lower():
                self.products.remove(product)
                print(f"{product_name} removed successfully.")
                return

        print(f"{product_name} not found.")


