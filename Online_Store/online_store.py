class Product:
    def __init__(self, name, price, stock_quantity):
        self.name = name
        self.price = price
        self.stock_quantity = stock_quantity

    def apply_discount(self):
        discount = float(input("Please enter your discount (0-100)"))
        if discount <  0 or discount > 100:
            return "No discount"
        else:
            self.price = self.price * (1 - discount / 100)
            return self.price
        
    def check_stock(self, quantity):
        if quantity >=self.stock_quantity:
            return f"Stock is: {self.stock_quantity}"
        else:
            return f"No stock"
        
    def get_details(self):
        return f"Product Name is: {self.name}. Product price: {self.price}. Product stock_quantity: {self.stock_quantity}"
    
class ShoppingCart:
    def __init__(self, items):
        self.items = items
        self.product = []

    def add_product(self, product):
        self.product.append(product)
        return self.product
    
    def remove_product(self, product):
        if product in self.product:
            self.product.remove(product)
            return self.product
        else:
            return "No product"
        
    def check_out(self,product:Product, quantity:int):
        if quantity <= product.stock_quantity:
            total_price = product.price * quantity
            product.stock_quantity -= quantity
            return f"Order successful for {quantity} {product.name}. Total price: ${total_price}. Remaining stock: {product.stock_quantity}."
        else:
            return f"Not enough stock for {product.name}. Available stock: {product.stock_quantity}."

class Store:
    def __init__(self, inventory:list, cart):
        self.inventory = inventory
        self.cart = cart

    def add_to_inventory(self, inventory):
        self.inventory.append(inventory)
        return self.inventory
    
    def list_inventory(self):
        return f"Inventory: {self.inventory}"
    
laptop = Product("Laptop", 1000, 10)  
smartphone = Product("Smartphone", 500, 15)

cart = ShoppingCart([])  
cart.add_product(laptop)
cart.add_product(smartphone)

print(laptop.apply_discount())
print(laptop.price)
print(cart.check_out(laptop, 5))  
print(cart.check_out(smartphone, 20)) 

print(f"Remaining Laptop Stock: {laptop.stock_quantity}")
print(f"Remaining Smartphone Stock: {smartphone.stock_quantity}")
