def acronymGenerator(text):

    # Splits the text into separate words
    words = text.split()

    # Where the acronym is created
    acronym = ""

    # Words to ignore
    ignoredWords = ["and", "or", "the", "a", "an", "of", "in", "on"]
    
    for word in words:

        # If the word is a member of the ignore list
        if word not in ignoredWords:

            # Capitalizes the first letter
            capital = word[0].capitalize()

            # Adds it to the acronym
            acronym += capital
    
    # Prints the acronym out
    print(acronym)
    return acronym

acronymGenerator("Federal Bureau of Intelligence")
