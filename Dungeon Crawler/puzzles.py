import random as randomizer

# Door game
def doorGame():
  door = input('You see three tunnels in front of you, marked 1-3. The voice commands you to pick the correct tunnel. ')
  correct_door = randomizer.choice(['1', '2', '3'])
      
  while door != correct_door:
    door = input('The voice informs that you picked the wrong tunnel. Try again ')
            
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
    print("Try again...")
    guess = input("Guess again: ")

  print("You guessed the right password!")

# Find the word that fits the given words
def wordPairs():
  pass

# Math puzzle
def mathLockGame():
    a = randomizer.randint(2, 12)
    b = randomizer.randint(2, 12)
    op = randomizer.choice(["+", "-", "*"])
    ans = 0
    
    while a < b:
       a = randomizer.randint(2, 12)

    if op == "+":
        ans = a + b
    elif op == "-":
        ans = a - b
    else:
        ans = a * b
    
    guess = input(f"Solve: {a} {op} {b} = ").strip()

    if guess != ans:
      print("That's not right.")
      guess = input(f"Solve: {a} {op} {b} = ").strip()

    print("You got it right.")
mathLockGame()