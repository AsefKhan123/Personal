def uniquenessChecker(string):
    
    # If the string is empty
    if string == "":
        return True
    
    # Normalize case so the checker can compare without case bias
    string = string.lower()

    # Stores all encountered characters
    seen_chars = []

    # Loops through the string to check for duplicates
    for char in string:

        # If the character was seen before
        if char in seen_chars:
            return False
        
        # If the character was not seen before
        seen_chars.append(char)

    return True  

print(uniquenessChecker("abcd"))
print(uniquenessChecker("hello"))
