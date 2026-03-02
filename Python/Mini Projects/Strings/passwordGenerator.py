# Imports randomness
from random import choice

def generatePassword():
    
    # Subsets
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    digits = "0123456789"
    symbols = "`!@#$%^&*()_-+={~[]}|:;'<,>.?/"
    characterPool = ""
    password = ""
    
    # Get the length from the user
    while True:
        try:
            length = int(input("How long is your password? "))
        except ValueError:
            print("Enter valid numbers.")
        if length < 4:
            print("Passwords have to be at least 4 characters long")
        else:
            break
    
    # Get what characters the password should have
    options = "12345"
    picked = ""
    print("1. Uppercase Characters")
    print("2. Lowercase Characters")
    print("3. Digits")
    print("4. Symbols")
    print("5. Done")
    
    # Build the character pool
    while True:
        charType = str(input("What character do you want? ")).lower()
        
        # Handling inputs
        if len(charType) != 1:
            print("Invalid length.")
        elif charType in picked:
            print("That has been picked already.")
        elif charType not in options:
            print("Invalid option")
        
        # Auto breaker
        if len(picked) == 4:
            break

        else:
            if charType == "1":
                characterPool += uppercase
                picked += charType
            elif charType == "2":
                characterPool += lowercase
                picked += charType
            elif charType == "3":
                characterPool += digits
                picked += charType
            elif charType == "4":
                characterPool += symbols
                picked += charType

            # If the user immediately breaks with no option selected
            elif charType == "5":
                if not picked:
                    print("Please select an option.")
                else:
                    break
    
    # Generating the password
    for character in range(1, length + 1):
        character = choice(characterPool)
        password += character

    print(f"Your password is: {password}")
    return password

generatePassword()
