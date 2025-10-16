# Welcome the user
print("Hi! Welcome to your banking portal!")

# Get the user's account
name = input("What is your name? ")



# Account format
class Account():
    def __init__(self, holder, ID, balance, type):
        self.holder = holder
        self.ID = ID
        self.balance = balance
        self.type = type

    def viewAccount():
        print("\n--- Account Details ---")
        print(f"Account Holder: {Account.holder}")
        print(f"Account ID: {Account.ID}")
        print(f"Balance: ${Account.balance:.2f}")
        print("-----------------------")
    
    def deposit():
        print()

    def withdraw():
        print()

    def createAccount():
        print()

    def deleteAccount():
        print("\n **Removing A Product From The Inventory**")
        print("------------------------------------")
        Account.viewAccounts()
        
        try:
            id = input("Enter the product ID: ")
        except ValueError:
            print("Invalid input. Setting PID to 0.")
            id = "0"

        to_delete_index = -1

        for i, product in enumerate(accounts):
            if product["ID"] == id:
                to_delete_index = i

        if to_delete_index == -1:
            print("No product with the given ID exists in our inventory.")
        else:
            removed_account = accounts.pop(to_delete_index)
            print(f"Account {removed_account['ID']} has been removed.")

        displayMenu()

# Menu
def displayMenu():
    print("BANKING APP")
    print("What would you like to do?")
    print("1. View all balances")
    print("2. Deposit from any account")
    print("3. Withdraw from any account")
    print("4. Create a new bank account")
    print("5. Exit")
    userSelection()

def userSelection():

    # The program stops running when the variable is False
    in_use = True
    
    choice = input("Which option do you want to pick? Please select a number 1-4. ")

    while in_use:
        # Which option runs?
        if choice == "1":
            print("You have decided to view the account's balance and history.")
            Account.viewAccount()
        elif choice == "2":
            print("You have decided to deposit to the account")
            Account.deposit()
        elif choice == "3":
            print("You have decided to withdraw from the account.")
            Account.withdraw()
        elif choice == "4":
            print("You have decided to create a new account.")
            Account.createAccount()
        elif choice == "5":
            print("You have decided to delete an account.")
            Account.deleteAccount()
        elif choice == "6":
            print("Thank you for checking on your balance")
            
            # Exits out of the program
            break
        # To handle random inputs
        else:
            print("You have not selected a number 1-4.")

Account.viewAccount()
