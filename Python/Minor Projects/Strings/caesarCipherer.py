def caesarCipher():

    # The alphabet in alphabetical order
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    
    # The resulting text
    newText = ""

    while True:
        try:
            method = str(input("What mode do you want to use? ")).lower().strip()
            text = str(input("What do you want to encrypt/decrypt? "))
            key = int(input("By how much do you want to shift the key? "))
          
        # If the key isn't an integer    
        except ValueError:
            print("Please enter valid inputs.")

        # If the user provided a negative key
        if key < 0:
            print("That key is impossible.")

        # If the user provided a key of 0
        elif key == 0:
            print("Encrypting or decrypting with a key of 0 is useless because the text is still the same.")

        else:

            # Encrypts the text
            if method == "encrypt":
                for character in text:
                    
                    # If the character is uppercase
                    if character.isupper():
                        oldIndex = alphabet.find(character.lower())
                        newIndex = (oldIndex + key) % len(alphabet)
                        newLetter = alphabet[newIndex].upper()
                        newText += newLetter

                    # If the character is lowercase
                    elif character.islower():
                        oldIndex = alphabet.find(character)
                        newIndex = (oldIndex + key) % len(alphabet)
                        newLetter = alphabet[newIndex].lower()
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
                        oldIndex = alphabet.find(character.lower())
                        newIndex = oldIndex - key

                        # Adding the new character
                        newLetter = alphabet[newIndex].upper()
                        newText += newLetter

                    # If the character is lowercase
                    elif character.islower():
                        oldIndex = alphabet.find(character)
                        newIndex = oldIndex - key

                        # Adding the new character
                        newLetter = alphabet[newIndex].lower()
                        newText += newLetter

                    # If the character isn't alphabetic
                    else:
                        newText += newLetter

                print(f"The decryption of the text '{text}' with the key of {key} is: {newText}.")
                return newText
            
            # If the user entered an invalid mode
            else:
                print("You didn't choose encrypt or decrypt mode. ")

caesarCipher()
