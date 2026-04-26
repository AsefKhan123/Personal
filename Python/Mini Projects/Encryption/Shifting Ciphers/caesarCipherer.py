# Imports the encrypter and decrypter
from caesarCipher import encrypt, decrypt

def caesarCipherer():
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

caesarCipherer()
