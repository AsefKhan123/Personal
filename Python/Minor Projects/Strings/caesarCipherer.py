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
                #break

            # If the user entered an invalid mode
            elif method != "encrypt" or method != "decrypt":
                print("You didn't choose encrypt or decrypt mode. ")
                #break
    
        # If the key isn't an integer    
        except ValueError:
            print("Please enter valid inputs.")

        else:

            # Encrypts the text
            if method == "encrypt":
                for character in text:
                    
                    # If the character is uppercase
                    if character.isupper():
                        oldIndex = upperAlphabet.find(character)
                        newIndex = (oldIndex + key) % len(upperAlphabet)
                        newLetter = upperAlphabet[newIndex]
                        newText += newLetter

                    # If the character is lowercase
                    elif character.islower():
                        oldIndex = lowerAlphabet.find(character)
                        newIndex = (oldIndex + key) % len(lowerAlphabet)
                        newLetter = lowerAlphabet[newIndex]
                        newText += newLetter

                    # If the character isn't alphabetic
                    else:
                        newText += character

                print(f"The encryption of '{text}' with the key of {key}: {newText}")
                return newText

            # Decrypts the text
            elif method == "decrypt":
                for character in text:

                    # If the character is uppercase
                    if character.isupper():
                        oldIndex = upperAlphabet.find(character)
                        newIndex = oldIndex - key
                        
                        # If the new index is less than 0
                        if newIndex < 0:
                            newIndex = newIndex + len(upperAlphabet)
                        newLetter = upperAlphabet[newIndex]
                        newText += newLetter

                    # If the character is lowercase
                    elif character.islower():
                        oldIndex = lowerAlphabet.find(character)
                        newIndex = oldIndex - key

                        # If the new index is less than 0
                        if newIndex < 0:
                            newIndex = newIndex + len(lowerAlphabet)
                        newLetter = lowerAlphabet[newIndex]
                        newText += newLetter

                    # If the character isn't alphabetic
                    else:
                        newText += newLetter

                print(f"The decryption of the text '{text}' with the key of {key} is: {newText}.")
                return newText

caesarCipher()
