def countVowels(string):
    
    # List of vowels
    vowels = "aeiou"

    # Vowel counter
    counter = 0

    # Iterates through the string
    for letter in string:

        # If the current letter is a vowel, add 1 to the counter
        if letter in vowels:
            counter += 1
    
    # Print the result
    print(f"There are {counter} vowels in this text.")

    return counter

countVowels("The Lion King")