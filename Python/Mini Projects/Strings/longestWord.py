def longestWord(sentence):

    # Splits the sentence into words
    words = sentence.split()
    longestWord = ""

    for word in words:

        # If the current word is longer than the current longest word
        if len(word) > len(longestWord):
            longestWord = word
    
    print(f"The longest word in this sentence is '{longestWord}'.")
    return longestWord, len(longestWord)

longestWord("The quick brown fox jumped over the lazy dog. ")
