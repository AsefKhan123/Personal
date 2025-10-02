import random as randomizer
import os as traveler

# Validating the guess
def checkWord(correct, incorrect, word, tries):
    guess = input("Please guess a letter: ").lower()
    
    # The guess was multiple letters or not a letter
    if len(guess) != 1 or not guess.isalpha():
        print("You need to guess a single letter. No numbers allowed.")
        return tries

    # The letter was guessed before
    if guess in correct or guess in incorrect:
        print("You already guessed that letter.")
        return tries

    # The letter is in the word
    if guess in word:
        print("The letter is in the word.")
        correct.append(guess)

    # The letter isn't in the word
    else:
        print("The letter is NOT in the word.")
        incorrect.append(guess)
        tries += 1

    return tries

# Prints out the partly-guessed word
def printWord(word, correct):
    progress = ''

    # Slowly reveals the word
    for letter in word:
        if letter in correct:
            progress += letter + ' '
        else:
            progress += '_ '
    print("Word: " + progress.strip())
    return progress.strip()

# Prints a stage of the spider for every incorrect guess
def printSpider(tries, lives):
    
    # Make sure tries is within range
    if tries < 0:
        tries = 0
    elif tries >= len(lives):
        tries = len(lives) - 1

    # Call the spider drawing function for the current try count
    lives[tries]()

# Randomly selects a word from the words.txt file  
def generateWord():
    
    # Gets words.txt's filepath
    base_path = traveler.path.dirname(__file__)
    file_path = traveler.path.join(base_path, "words.txt")

    # Safely opens words.txt
    with open(file_path, 'r') as list:
        words = list.read().split()

    word = randomizer.choice(words)
    print('Word = ' + '_' * len(word))
    return word

# Custom intro for the player
def introduction():
  name = input("What is your name? ")
  print(f"""
      _____________________
      |                   |
      |  Welcome, {name}  |
      |                   |
      _____________________
     """)
  print("You have to guess the secret word before a spider is drawn.")
