def checkAnagram():

    # Gets input from the user
    string = str(input("Enter first string. "))
    string2 = str(input("Enter second string. "))

    # Checks if the user entered something
    while string == "" or string2 == "":
        print("You haven't entered anything to compare.")
        string = str(input("Enter first string. "))
        string2 = str(input("Enter second string. "))

    string = string.strip().lower()
    string2 = string2.strip().lower()

    # If the strings are different lengths
    if len(string) != len(string2):
        print("These two strings are not anagrams because they're not the same length.")
        return False

    # Formats both strings so only numbers and letters are compared
    newString = ""
    for char in string:
        if char.isalnum():
            newString += char
    
    newString2 = ""
    for char in string2:
        if char.isalnum():
            newString2 += char

    # If checking through the strings set either new string empty
    if newString == "" or newString2 == "":
        print("You only entered non-alphanumeric characters, so there was nothing to compare.")
        return False

    # Actually compares the new strings
    for i in range(len(newString)):
        if newString[i] not in newString2:
            print(f"These two strings aren't anagrams because they have unique characters at index {i}.")
            return False

    # If the new strings share the same characters
    print("These two strings are anagrams.")
    return True

checkAnagram()
