from re import sub as substitute

def buildURLSlug():

    # Getting the string that will be converted
    phrase = str(input("Enter a string, and this function will convert it into a valid URL slug. ")).lower()
    urlSlug = ""

    # The actual formatting of the string
    for character in phrase:
        if character.isalnum() or character.isspace():
            urlSlug += character

    # Clearing all whitespace
    urlSlug = substitute(r'\s+', '-', urlSlug)

    # Printing the string
    if not urlSlug:
        print("There is no URL slug becuase you didn't enter a string to convert.")
    else:
        print(f"The new URL-style slug is: {urlSlug}")
    
    return urlSlug

buildURLSlug()
