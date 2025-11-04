# Generates a random ID for each product
import random

# Initial inventory
inventory = [
  {'ID': 4327, 'Type': 'Shoes', 'Price': 100.0, 'Count': 20},
  {'ID': 3915, 'Type': 'T-shirts', 'Price': 43.5, 'Count': 32},
  {'ID': 2119, 'Type': 'Pants', 'Price': 34.0, 'Count': 19},
  {'ID': 1194, 'Type': 'Jumpers', 'Price': 250.0, 'Count': 5},  
  {'ID': 1300, 'Type': 'Blouse', 'Price': 24.76, 'Count': 3},
  {'ID': 1118, 'Type': 'Dress', 'Price': 50.0, 'Count': 10}, 
  {'ID': 1664, 'Type': 'Suits', 'Price': 250.0, 'Count': 5}
] 

# Format new products must have in the system
class Product():
    def __init__(self, type, price, quantity):
        self.id = random.randint(1000, 5000)
        self.type = str(type)
        self.price = float(price)
        self.quantity = int(quantity)

    def features(self):
        return {
            "ID": self.id, 
            "Type": self.type, 
            "Price": self.price, 
            "Quantity": self.quantity
            }

# Menu
def displayMenu():
    print("GEN Z STORE INVENTORY SYSTEM")
    print("What would you like to do?")
    print("1. View Inventory")
    print("2. Add Product")
    print("3. Remove Product")
    print("4. Exit")
    userSelection()

# User gets to choose
def userSelection():

# The program stops running when the variable is False
    in_use = True
                
    choice = input("Which option do you want to pick? Please select a number 1-4. ")

    while in_use:
    # Which option runs?
        if choice == "1":
            print("You have decided to view the store's inventory.")
            displayInventory()
        elif choice == "2":
            print("You have decided to add a new product to the store's inventory")
            addProduct()
        elif choice == "3":
            print("You have decided to remove a product from the store's inventory.")
            removeProduct()
        
        # Exits out of the program
        elif choice == "4":
            print("Thank you for checking on the store's inventory")
            break

        # To handle random inputs
        else:
            print("You haven't entered a valid option")

# Display current inventory
def displayInventory():
    print("\n GEN-Z STORE INVENTORY")
    for item in inventory:
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        for key, value in item.items():
            print(f"{key}: {value}")

# Adding products
def addProduct():
    print("\n **Adding A New Product To The Inventory**")
    print("------------------------------------")
    
    # Prompts the user to enter the relevant values for the product
    type = str(input("Enter a type: "))
    price = float(input("Enter a price: "))
    quantity = int(input("Enter a quantity: "))

    # Checks for right value types
    try:
        type = str(input("Enter a type: "))
    except ValueError:
        print("Try again.")
        type = str(input("Enter a type: "))

    try:
        price = float(input("Enter a price: "))
    except ValueError:
        print("Try again.")
        price = float(input("Enter a price: "))

    try:
        quantity = int(input("Enter a quantity: "))
    except ValueError:
        print("Try again.")
        quantity = int(input("Enter a quantity: "))

    # Creates the new product
    new_product = Product(type, price, quantity)

    # Adds the new product to the inventory 
    inventory.append(new_product.features())
    print(f"You have added {new_product.quantity} {new_product.type} for ${new_product.price} each.")
    print()
    displayMenu()

# Deleting products
def removeProduct():
    print("\n **Removing A Product From The Inventory**")
    print("------------------------------------")
    displayInventory()
    
    try:
        id = input("Enter the product ID: ")
    except ValueError:
        print("Invalid input. Setting PID to 0.")
        id = "0"

    to_delete_index = -1

    for i, product in enumerate(inventory):
        if product["ID"] == id:
            to_delete_index = i

    if to_delete_index == -1:
        print("No product with the given ID exists in our inventory.")
    else:
        removed_product = inventory.pop(to_delete_index)
        print(f"Product {removed_product['ID']} has been removed.")

    displayMenu()
displayMenu()
