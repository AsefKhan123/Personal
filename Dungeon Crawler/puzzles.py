import random as randomizer
import os as screen

# Door game
def doorGame():
  door = input('You see three tunnels in front of you, marked 1-3. The voice commands you to pick the correct tunnel. ')
  correct_door = randomizer.choice(['1', '2', '3'])
  
  # Checks if the user didn't guess the right door
  while door != correct_door:
    door = input("The voice informs that you picked the wrong tunnel. Try again ")
            
  # If the door is the correct one
  print("You guessed the right tunnel, You can continue exploring the maze.")

# Password game
def passwordGame():
  # Possible passwords
  possible_password = ["raspberry", "grape", "lime", "mango", "cherry", "watermelon", "coconut", "dragonfruit", "peach", "banana", "papaya", "pineapple"]

  # Randomly selects a password
  password = randomizer.choice(possible_password)

  print("Please pick a password from the following options.")

  # Print each possible password
  for fruit in possible_password:
    print("- " + fruit.capitalize())

  # Prompts the user to provide a guess to the password
  guess = input("Guess: " )

  # Checks if the guess is correct
  while guess.lower() != password:
    screen.clear()
    guess = input("Guess again: ")

  print("You guessed the right password!")

# Find the word that fits the given words
def wordPairs():
  pass

# Math game
def mathGame():
    
    # Prints the story
    print("You see a screen with blanks on it. The voice tells you that a random math puzzle will appear on the screen, and it instructs you to solve the puzzle once it appears.")

    # Generates three random numbers and an operation
    a = randomizer.randint(2, 12)
    b = randomizer.randint(2, 12)
    c = randomizer.randint(2, 12)
    op = randomizer.choice(["+", "-", "*"])
    ans = 0
    
    # Ensures negative numbers cannot appear
    while a < b:
       a = randomizer.randint(2, 12)

    # Solves the puzzle depending on the random operator
    if op == "+":
        ans = (a + b) * c
    elif op == "-":
        ans = (a - b) * c
    else:
        ans = (a * b) * c
    
    # Presents the puzzle
    guess = input(f"Solve: ({a} {op} {b}) * {c} = ").strip()

    # Checks if the guess is correct
    if guess != ans:
      screen.clear()
      guess = input(f"Solve: {a} {op} {b} = ").strip()

    print("You got it right. The voice allows you to move on and continue exploring the maze.")

# Palindrome game
def palindromeGame():
  pass

# Number guessing game
def numberGame():
  pass
