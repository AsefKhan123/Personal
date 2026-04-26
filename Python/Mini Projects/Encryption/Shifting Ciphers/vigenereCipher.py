# Imports the encrypter and decrypter
from caesarCipher import encrypt, decrypt

def vigenereCipherer():
    while True:
        try:
            method = str(input("What mode do you want to use? ")).lower().strip()
            text = str(input("What do you want to encrypt/decrypt? "))
            key = str(input("By how much do you want to shift the key? "))
            
        # If the key isn't an integer    
        except ValueError:
            print("Please enter valid inputs.")

        else:
            break

    # Encrypts the text if the user enters "encrypt"
    if method == "encrypt":
        newText = encrypt(text, key)
        print(f"The encryption of '{text}' with the key of {key}: {newText}")


    # Decrypts the text if the user enters "decrypt"
    elif method == "decrypt":
        newText = decrypt(text, key)
        print(f"The decryption of the text '{text}' with the key of {key} is: {newText}.")

    # If the user entered an invalid mode
    else:
        print("You didn't choose encrypt or decrypt mode. ")
