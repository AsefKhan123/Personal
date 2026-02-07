def caesarCipher():

    while True:
        try:
            method = str(input("What mode do you want to use? ")).lower()
            text = str(input("What do you want to encrypt? "))
            key = int(input("By how much do you want to shift the key? "))            
            
            if method == "encrypt":
                encrypt(text, key)

            elif method == "decrypt":
                decrypt(text, key)

            else:
                print("You didn't choose encrypt or decrypt mode. ")
        
        except ValueError:
            print("Please enter valid inputs.")

        else:
            break


def encrypt(text, key):

    # The alphabet in alphabetical order
    lowerAlphabet = "abcdefghijklmnopqrstuvwxyz"
    upperAlphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def decrypt(text, key):
    encrypt(text, -1 * key)


caesarCipher()
