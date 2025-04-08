class Shop:
    def __init__(self, shop_name, location, is_open, sales):
        self.shop_name = shop_name
        self.items = []
        self.location = location
        self.is_open = is_open
        self.sales = sales

    def add_item(self, item):
        self.items.append(item)
        return self.items
    
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            return self.items
        else:
            return "No items remove"
        
    def open_shop(self):
        if self.is_open:
            return "Open is shop"
        
    def close_shop(self):
        if not self.is_open:
            return "Close is shop"
        
    def generate_sales_report(self):
        total_sales = 0
        total_items_sold = 0
        report = f"Sales Report for {self.shop_name} at {self.location}:\n"  # Corrected here

        for item_name, quantity, price in self.sales:
            total_sales +=  quantity * price
            total_items_sold += quantity
            report += f"Item: {item_name}. Quantity Sold: {quantity}, Price: {price} each\n"

        report += f"\nTotal Items Sold: {total_items_sold}\n"
        report += f"Total Sales Revenue: ${total_sales}\n"
        
        return report
    
    def get_shop_info(self):
        return f"Shop name: {self.shop_name}. Shop items: {self.items}. Shop location: {self.location}. Shop is open: {self.is_open}. Shop sales: {self.sales}"


shop = Shop(shop_name="Tech Store", location="New York", is_open=True, sales=[("Laptop", 5, 1000), ("Headphones", 10, 50), ("Smartphone", 3, 700)])
shop.add_item("Smartwatch")
print(shop.generate_sales_report())
print(shop.get_shop_info())
