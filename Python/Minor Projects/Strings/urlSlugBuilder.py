def buildURLSlug():

    # Getting the string that will be converted
    phrase = str(input("Enter a string, and this function will convert it into a valid URL slug. ")).lower()
    urlPhrase = ""

    # The actual formatting of the string
    for character in phrase:
        
        # If the current character is a phrase, replace it with an underscore
        if character.isspace():
            urlPhrase = phrase.replace(character, "_")

        # Removes all characters except alphanumeric characters and underscores
        elif (not character.isalnum()) or character == "_":
            urlPhrase = phrase.replace(character, "")

    # Printing the string
    if not urlPhrase:
        print("There is no URL slug becuase you didn't enter a string to convert.")
    else:
        print(f"The new URL-style phrase is: {urlPhrase}")
    
    return urlPhrase

buildURLSlug()
