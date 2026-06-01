class Product:
    def __init__(self, product_id, name, price, quantity):
        # TODO: Initialise attributes
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        pass

    def update_stock(self, amount):
        # TODO: Modify stock level safely
        if self.quantity + amount >= 0:
            self.quantity += amount
        else:
            print("Not enough stock")

    def get_total_value(self):
        # TODO: Calculate and return financial value
        return self.price * self.quantity 

    def __str__(self):
        # TODO: Format output nicely
        return f"ID: {self.product_id} | {self.name} (${self.price}) | Stock : {self.quantity}"

class Inventory:
    def __init__(self):
        self.products = {} # Maps product_id -> Product object

    def add_product(self, product):
        # TODO: Add to dictionary
        self.products.update({'product' : product})
        pass

    def restock(self, product_id, amount):
        # TODO: Find the product by its ID and increases its quantity
        self.product[product_id].update_stock(amount)
        pass

    def display_all(self):
        # TODO: Iterate and print
        pass

if __name__ == "__main__": # research what __main__ and __name__ actually does!
    # TODO: Write a while loop to interact with user 
    print("Welcome to the Inventory Manager")