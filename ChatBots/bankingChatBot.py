# Random number generator
import random as generator

# Welcome the user
print("Hi! Welcome to Texas Education Agency! What is your name?")

# Get the user's name
name = input("What is your name? ")

# Account format
class Account():
    def __init__(self, id, username, password, balance):
        self.id = generator(0, 5000)
        self.username = username
        self.password = password
        self.balance = balance

# Menu
def displayMenu():
    print("BANKING APP")
    print("What would you like to do?")
    print("1. View balance and recent history")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Create a new bank account")
    print(". Exit")
    userSelection()

def userSelection():

    # The program stops running when the variable is False
    in_use = True
    
    choice = input("Which option do you want to pick? Please select a number 1-4. ")

    while in_use:
        # Which option runs?
        if choice == "1":
            print("You have decided to view the account's balance and history.")
            viewAccount()
        elif choice == "2":
            print("You have decided to deposit")
            deposit()
        elif choice == "3":
            print("You have decided to withdraw from the account.")
            withdraw()
        #          elif choice == "5":
        #   print("Thank you for checking on the store's inventory")
            
            # Exits out of the program
        #   break
        # To handle random inputs
        else:
            print("You have not selected a number 1-4.")