# Generate an ID
import random as generate

# Clears the screen
import os as screen

# Keeps the screen for a short time
import time

# Welcome the user
print("Hi! Welcome to your banking portal!")

# Get the user's name
name = input("What is your name? ")

class Account:

    # Account format
    def __init__(self, holder, balance, type, ID):
        self.holder = str(holder)
        self.balance = float(balance)
        self.ID = generate.randint(0, 5000)
        self.type = float(type)

    # Returns all the info about an account
    def features(self):
        return {
            "ID": self.ID,
            "Type": self.type,
            "Balance": self.balance,
            "Holder": self.holder
        }
    
    # Deposits to an account
    def deposit(self):
        while True:
            try:
                deposit = float(input("How much do you want to deposit? "))

                # If the deposit is positive
                if deposit > 0:
                    self.balance += deposit
                    print(f"Deposited ${deposit:.2f}.")
                    break
                
                # If the deposit is negative
                else:
                    print("Deposit must be positive.")

            # If the deposit isn't a number
            except ValueError:
                print("Enter a valid number.")

    # Withdraws from an account
    def withdraw(self):
        while True:
            try:
                withdrawal = float(input("How much do you want to withdraw? "))
                
                # If the withdrawal is a positive number less than the balance
                if 0 < withdrawal <= self.balance:
                    self.balance -= withdrawal
                    print(f"Withdrew ${withdrawal:.2f}.")
                    break
                
                # If the withdrawal is more than the balance
                elif withdrawal > self.balance:
                    print("Insufficient funds.")

                # If the withdrawal is negative
                else:
                    print("Withdrawal must be positive.")
            
            # If the withdrawal isn't a number
            except ValueError:
                print("Enter a valid number.")

    # Views all accounts
    def viewAccount(self):
        print("\n--- Account Details ---")
        print(f"Account Holder: {self.holder}")
        print(f"Account ID: {self.ID}")
        print(f"Balance: ${self.balance:.2f}")
        print(f"Type: {self.type}")
        print("-----------------------")

# Starter accounts
accounts = [
    Account("Asef Khan", 100.00, "Checking", 4327),
    Account("Afsana Afroze", 30000.00, "Savings", 3915)
]

# Creates a new account
def createAccount():
    print("---Creating a new account---")
        
    while True:
        try:
            type = str(input("What kind of account do you want to have? "))
            amount = float(input("How much money do you want to deposit in your new account? $"))
            holder = str(input("What name should the account be under? "))
        
        except ValueError:
            print("Enter only valid inputs")
        
        else:
            break

    account = Account(holder, amount, type)
    accounts.append(account)

    print(f"You have added a {account.type} account with ${account.balance:.2f} under the name of {account.holder}")
    print(f"Your account ID is {account.ID}")

# Menu
def displayMenu():
    print("\nBANKING APP")
    print("What would you like to do?")
    print("1. View all balances")
    print("2. Deposit from any account")
    print("3. Withdraw from any account")
    print("4. Create a new bank account")
    print("5. Exit")
    userSelection()

# Finds an account by ID
def selectAccount():
    while True:
        try:
            ID = int(input("Enter the account ID: "))

            # Searches for the account
            for acc in accounts:
                if acc.ID == ID:
                    return acc
            
            # If the account isn't found
            print("Account not found.")
        
        except ValueError:
            print("Enter a valid account ID.")

# User selection
def userSelection():
    while True:
        choice = input("\nWhich option do you want to pick? Please select a number 1-5: ")

        if choice == "1":
            screen.system("clear")
            time.sleep(1)
            for acc in accounts:
                acc.viewAccount()

        elif choice == "2":
            screen.system("clear")
            time.sleep(1)
            acc = selectAccount()
            if acc:
                acc.deposit()

        elif choice == "3":
            screen.system("clear")
            time.sleep(1)
            acc = selectAccount()
            if acc:
                acc.withdraw()

        elif choice == "4":
            screen.system("clear")
            createAccount()

        elif choice == "5":
            print("Thank you for checking on your bank accounts.")
            break
        
        # To handle random inputs
        else:
            print("You have not selected a number 1-5.")

displayMenu()
