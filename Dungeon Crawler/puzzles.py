import random as randomizer

def doorGame():
  door = input('You see three tunnels in front of you, marked 1-3. The voice commands you to pick the correct tunnel. ')
  correct_door = randomizer.choice(['1', '2', '3'])
  
  while door != correct_door:
    door = input('The voice informs that you picked the wrong tunnel. Try again ')
  
  # If the door is the correct one
  print("You guessed the right tunnel, You can continue exploring the maze.")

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
    print("Try again...")
    guess = input("Guess again: ")

  print("You guessed the right password!")

def wordPairs():
  pass

def doorPuzzle():
  pass

def orderPuzzle():
  pass