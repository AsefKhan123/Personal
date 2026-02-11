def caesarCipher():

    # The alphabet in alphabetical order
    lowerAlphabet = "abcdefghijklmnopqrstuvwxyz"
    upperAlphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    # The resulting text
    newText = ""

    while True:
        try:
            method = str(input("What mode do you want to use? ")).lower().strip()
            text = str(input("What do you want to encrypt/decrypt? "))
            key = int(input("By how much do you want to shift the key? "))

            # If the user provided a negative key
            if key < 0:
                print("That key is impossible.")

            # If the user entered an invalid mode
            if method != "encrypt" or method != "decrypt":
                print("You didn't choose encrypt or decrypt mode. ")
        
        # If the key isn't an integer
        except ValueError:
            print("Please enter valid inputs.")

        else:

            # Encrypts the text
            if method == "encrypt":
                for letter in text:
                    if letter.isupper():
                        oldIndex = upperAlphabet.find(letter)
                        if oldIndex >= 0:
                            newIndex = (oldIndex + key) % len(upperAlphabet)
                            newLetter = upperAlphabet[newIndex]
                            newText += newLetter
                    elif letter.islower():
                        oldIndex = lowerAlphabet.find(letter)
                        if oldIndex >= 0:
                            newIndex = oldIndex + key
                            newLetter = lowerAlphabet[newIndex]
                            newText += newLetter
                    else:
                        newText += newLetter
                print(f"The encryption of '{text}' with the key of {key}: {newText}")
                return newText

            # Decrypts the text
            elif method == "decrypt":
                for letter in text:
                    if letter.isupper():
                        letterIndex = upperAlphabet.find(letter)
                        newIndex = letterIndex - key
                        newLetter = upperAlphabet[newIndex]
                        newText += newLetter
                        pass
                    elif letter.islower():
                        letterIndex = lowerAlphabet.find(letter)
                        newIndex = letterIndex - key
                        newLetter = lowerAlphabet[newIndex]
                        newText += newLetter
                    else:
                        newText += newLetter
                print(f"The decryption of the '{text}' with the key of {key} is: {newText}.")
                return newText

caesarCipher()
