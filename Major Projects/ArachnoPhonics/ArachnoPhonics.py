# Imports the spider drawing
import spider as drawing
# Imports the functions
import functions as function
# Imports display cleaner
import os as cleaner

# Number of incorrect guesses
tries = 0

# Types of guesses
correct = []
incorrect = []

# Lives
lives = [drawing.spider_0, 
         drawing.spider_1, 
         drawing.spider_2, 
         drawing.spider_3, 
         drawing.spider_4, 
         drawing.spider_5, 
         drawing.spider_6]

playAgain = True

name = input("What is your name? ")
print(f"""
      _____________________
      |                   |
      |  Welcome, {name}  |
      |                   |
      _____________________
    """)
print("You have to guess the secret word before a spider is drawn.")

# Choose a random word
word = function.generateWord()

# Game loop
while playAgain:
    tries = function.checkWord(correct, incorrect, word, tries)
    cleaner.system("clear")
    progress = function.printWord(word, correct)
    function.printSpider(tries, lives)
    print(f"Incorrect Guesses = {incorrect}")

    # Win/lose checker
    # Win
    if "_" not in progress:
        print("You won!")
        replay = input("Do you want to play again? Y/N ")
        if replay == "Y":
            cleaner.system("clear")
            tries = 0
            list.clear(correct)
            list.clear(incorrect)
            word = function.generateWord()
        elif replay == "N":
            print("Goodbye!")
            playAgain = False
        playAgain = False
        break

    # Lose
    elif tries >= len(lives) - 1:
        print(f"You lost... The word was: {word}")
        replay = input("Do you want to play again? Y/N ")
        if replay == "Y":
            cleaner.system("clear")
            tries = 0
            list.clear(correct)
            list.clear(incorrect)
            word = function.generateWord()
        elif replay == "N":
            print("Goodbye!")
            playAgain = False
            break
