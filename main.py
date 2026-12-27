
from product import Product
from product_manager import ProductManager


# Kreiranje ProductManager objekta
manager = ProductManager()

# Dodavanje proizvoda
product1 = Product("Laptop", 1500, 7)
product2 = Product("Mouse", 30, 20)
product3 = Product("Keyboard", 80, 10)

manager.add_product(product1)
manager.add_product(product2)
manager.add_product(product3)

