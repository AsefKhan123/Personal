def checkAnagram():
    string = str(input("Enter first string. "))
    string2 = str(input("Enter second string. "))

    string = string.strip().lower()
    string2 = string2.strip().lower()

    if len(string) != len(string2):
        print("These two strings are not anagrams because they're not the same length.")
        return False

    for x in string:
        if not x.isalnum():
            string.remove(x)

checkAnagram()
