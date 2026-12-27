
from product import Product
from product_manager import ProductManager


# Kreiranje ProductManager objekta
manager = ProductManager()

# Dodavanje proizvoda
product1 = Product("Laptop", 1500, 6)
product2 = Product("Mouse", 30, 20)
product3 = Product("Keyboard", 80, 10)

manager.add_product(product1)
manager.add_product(product2)
manager.add_product(product3)

# Prikaz svih proizvoda
print("AVAILABLE PRODUCTS:")
manager.display_products()

# Prikaz ukupne vrednosti inventara
print("Total inventory value:", manager.calculate_inventory_value(), "KM")


import random
from cart import Cart

# Kreiranje korpe
cart = Cart()

# Nasumicno biranje tri proizvoda
selected_products = random.sample(manager.products, 3)

# Dodavanje proizvoda u korpu
for product in selected_products:
    cart.add_to_cart(product)

# Prikaz sadrzaja korpe
cart.display_cart()

# Ukupna vrednost korpe
print("Total cart value:", cart.calculate_total(), "KM")
