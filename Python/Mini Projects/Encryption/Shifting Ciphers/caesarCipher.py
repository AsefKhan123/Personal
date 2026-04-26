# The resulting text
newText = ""

# The alphabet
alphabet = "abcdefghijklmnopqrstuvwxyz"

# Encrypter
def encrypt(text, key):

    # Makes the newText variable editable
    global newText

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

    return newText

# Decrypter
def decrypt(text, key):

    # Makes the newText variable editable
    global newText
    
    for character in text:

        # If the character is uppercase
        if character.isupper():
            oldIndex = alphabet.find(character.lower())
            newIndex = oldIndex - key

            # Adding the new character
            newLetter = alphabet[newIndex]
            newText += newLetter.upper()

        # If the character is lowercase
        elif character.islower():
            oldIndex = alphabet.find(character)
            newIndex = oldIndex - key

            # Adding the new character
            newLetter = alphabet[newIndex]
            newText += newLetter.lower()

        # If the character isn't alphabetic
        else:
            newText += newLetter

    return newText
