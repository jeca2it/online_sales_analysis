
from product import Product
from product_manager import ProductManager


# Kreiranje ProductManager objekta
manager = ProductManager()

# Dodavanje proizvoda
product1 = Product("Laptop", 1500, 5)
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
