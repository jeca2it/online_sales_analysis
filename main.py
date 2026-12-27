
from product import Product
from product_manager import ProductManager
import random
from cart import Cart

# Kreiranje ProductManager objekta
manager = ProductManager()

# Dodavanje proizvoda
product1 = Product("Laptop", 1500, 7)
product2 = Product("Mouse", 30, 20)
product3 = Product("Keyboard", 80, 10)

manager.add_product(product1)
manager.add_product(product2)
manager.add_product(product3)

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
