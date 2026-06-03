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

    def sell_product(self, product_id, amount):
        self.product[product_id].update_stock(-amount)
        pass

    def display_all(self):
        # TODO: Iterate and print
        for product in self.products.values():
            print(product)

if __name__ == "__main__": # research what __main__ and __name__ actually does!
    # TODO: Write a while loop to interact with user 
    Inventories = Inventory()
    while True: 
        print("""Welcome to the Inventory Manager
    1. Add New Product
    2. View All Inventory
    3. Update Product Stock (Buy/Sell)
    4. Exit""")
        options = input("Choose an option (1/2/3/4) : ")

        if options == '1':
            product_add = input("What is the name of the product : ")
            Inventories.add_product(product_add)
        elif options == '2':
            Inventories.display_all()
        elif options == '3':
            while True:
                print("""Would you like to buy or sell?
1. Buy
2. Sell""")
                option = input("Choose an option (1/2) : ")
                if option == "1":
                    Inventories.restock()
                elif option == "2":
                    Inventories.sell_product()
                else:
                    print("Invalid Choice. Please try again.")
        elif options == '4':
            break
        else:
            print("Invalid Choice. Please try again.")