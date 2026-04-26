# Imports the encrypter and decrypter
from caesarCipher import encrypt, decrypt

def ROTCipherer():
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
        newText = encrypt(text, 13)
        print(f"The encryption of '{text}' is: {newText}")


    # Decrypts the text if the user enters "decrypt"
    elif method == "decrypt":
        newText = decrypt(text, 13)
        print(f"The decryption of the text '{text}' is: {newText}.")


    # If the user entered an invalid mode
    else:
        print("You didn't choose encrypt or decrypt mode. ")

ROTCipherer()
