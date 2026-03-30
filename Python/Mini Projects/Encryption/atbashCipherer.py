# The resulting text
newText = ""

# The alphabet
alphabet = "abcdefghijklmnopqrstuvwxyz"
reversedAlphabet = alphabet[::-1]

def atbashCipher(text):
    
    # Makes the newText variable editable
    global newText

    for character in text:
        if character.isupper():
            index = alphabet.find(character.lower())
            newLetter = alphabet[-index].upper()
            newText += newLetter

        elif character.islower():
            index = alphabet.find(character)
            newLetter = alphabet[-index].lower()
            newText += newLetter

        else:
            newText += character

    return newText

def atbashCipherer():
    while True:
        try:
            method = str(input("What mode do you want to use? ")).lower().strip()
            text = str(input("What do you want to encrypt/decrypt? "))
            
        # If the key isn't an integer    
        except ValueError:
            print("Please enter valid inputs.")

        else:
            break

    # Encrypts the text if the user enters "encrypt"
    if method == "encrypt":
        newText = atbashCipher(text)
        print(f"The encryption of '{text}': {newText}")

    # Decrypts the text if the user enters "decrypt"
    elif method == "decrypt":
        newText = atbashCipher(text)
        print(f"The decryption of the encrypted text {text}: {newText}")

atbashCipherer()
