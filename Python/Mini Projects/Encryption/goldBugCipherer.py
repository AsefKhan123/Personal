alphabet = "abcdefghijklmnopqrstuvwxyz"
goldBugAlphabet = "52-†81346,709*‡.$();?¶]¢:["
newText = ""

def encrypt(text):

    global newText
    
    for character in text:
        
        if character.isupper():
            index = alphabet.find(character.lower())
            newCharacter = goldBugAlphabet[index]
            newText += newCharacter

        elif character.islower():
            index = alphabet.find(character)
            newCharacter = goldBugAlphabet[index]
            newText += newCharacter

        else:
            newText += character
    
    return newText

def decrypt(text):
    
    global newText

    for character in text:
    
        # If the character isn't in the Gold Bug alphabet or not a space
        if character not in goldBugAlphabet and not character.isspace():
            print(f"{character} isn't in the Gold Bug alphabet.")
            return newText
    
        else:
    
            if character in goldBugAlphabet:
                index = goldBugAlphabet.find(character)
                letter = alphabet[index]
                newText += letter

            else:
                newText += character

    return newText

def goldBugCipherer():
    while True:
        try:
            method = str(input("What mode do you want to use? ")).lower()
            text = str(input("What do you want to encrypt/decrypt? "))
            
        # If the key isn't an integer    
        except ValueError:
            print("Please enter valid inputs.")

        else:
            break

    # Encrypts the text if the user enters "encrypt"
    if method == "encrypt":
        newText = encrypt(text)
        print(f"The encryption of '{text}': {newText}")

    # Decrypts the text if the user enters "decrypt"
    elif method == "decrypt":
        newText = decrypt(text)
        if not newText:
            return
        else:
            print(f"The decryption of the encrypted text {text} without preserving cases: {newText}")

goldBugCipherer()