import random as randomizer
import os as screen

# Door game
def doorGame():
	door = input('You see three tunnels in front of you, marked 1-3. The voice commands you to pick the correct tunnel. ')
	correct_door = randomizer.choice(['1', '2', '3'])
	
	# Checks if the user didn't guess the right door
	if door != correct_door:
		door = input("The voice informs that you picked the wrong tunnel. Try again ")
		return False
			
	# If the door is the correct one
	else:
		print("You guessed the right tunnel, You can continue exploring the maze.")
		return True

# Password game
def passwordGame():
	possiblePasswords = ["raspberry", "grape", "lime", "mango", "cherry", "watermelon", "coconut", "dragonfruit", "peach", "banana", "papaya", "pineapple"]

	# Randomly selects a password
	password = randomizer.choice(possiblePasswords)

	print("Please pick a password from the following options.")

	# Print each possible password
	for fruit in possiblePasswords:
		print("- " + fruit.capitalize())

	# Prompts the user to provide a guess to the password
	guess = input("Guess: " )

	# Checks if the guess is correct
	if guess.lower() == password:
		print("You guessed the right password!")
		return True
	else:
		print("You didn't guess the right password...")
		return False

# Math game
def mathGame():
	print("You see a screen with blanks on it. The voice tells you that a random math puzzle will appear on the screen, and it instructs you to solve the puzzle once it appears.")

	# Generates three random numbers and an operation
	a = randomizer.randint(2, 12)
	b = randomizer.randint(2, 12)
	c = randomizer.randint(2, 12)
	operation = randomizer.choice(["+", "-", "*"])
	ans = 0
	
	# Ensures negative numbers cannot appear
	while a < b:
		a = randomizer.randint(2, 12)

	# Solves the puzzle depending on the random operator
	if operation == "+":
		ans = (a + b) * c
	elif operation == "-":
		ans = (a - b) * c
	else:
		ans = (a * b) * c
	
	# Presents the puzzle
	guess = input(f"Solve: ({a} {operation} {b}) * {c} = ").strip()

	# Checks if the puzzle was correctly solved
	if int(guess) == ans:
		print("You got it right. The voice allows you to move on and continue exploring the maze.")
		screen.system("clear")
		return True
	else:
		print("The voice informs that the puzzle wasn't solved correctly...")
		return False

# Number guessing game
def numberGame():
	print("The voice instructs you to guess a number between 1 and 100 under 10 tries.")
	attempts = 10
	target = randomizer.randint(1, 100)
	
	# Main loop
	for attempt in range(1, attempts + 1):
		guess = input(f"Guess {attempt}: ")
		
		# Handling the guess
		if not guess.isdigit():
			print("Invalid guess. Guess again.")
		elif guess > target:
			print("Too high. Guess lower.")
		elif guess < target:
			print("Too low. Guess higher.")

		# If the user guessed correctly
		else:
			print("The voice congratulates you on guessing the correct number!")
			return True

	# If the target wasn't guessed under 10 tries	
	print("You failed to guess the correct code...")
	return False

# Rock, paper, scissors
def rockPaperScissors():
	print("The voice invites you to play Rock, Paper, Scissors")
	list = ["rock", "paper", "scissors"]
	
	# Randomly picks a choice
	computer = randomizer.choice(list)
	
	# Asks the user's choice
	user = input("What move do you play? ").lower()

	# If the user picked rock
	if user == "rock":
		if computer == "rock":
			print("Draw")
			return False
		elif computer == "paper":
			print("Lose")
			return False
		elif computer == "scissors":
			print("Win")
			return True
	
	# If the user picked paper
	elif user == "paper":
		if computer == "rock":
			print("Win")
			return True
		elif computer == "paper":
			print("Draw")
			return False
		elif computer == "scissors":
			print("Lose")
			return False
	
	# If the user picked scissors
	elif user == "scissors":
		if computer == "rock":
			print("Lose")
			return False
		elif computer == "paper":
			print("Win")
			return True
		elif computer == "scissors":
			print("Draw")
			return False
	
	# If the user's choice was invalid
	else:
		print("Invalid choice. Computer auto-wins") 
		return False

# Code guessing game
def codeGame():

	# How the code is generated
	digits = list("0123456789")
	first = randomizer.choice("123456789")
	digits.remove(first)
	rest = randomizer.sample(digits, 3)
	code = first + "".join(rest)

	# Explaining the rules of the game
	attempts = 10
	print(f"You have {attempts} attempts to guess the code.")
	print("Bulls mean you guessed the right number at the right spot.")
	print("Cows mean you guessed the right number at the wrong spot.")
	print("Hint: All 4 characters are unique.")

	# Main loop
	for turn in range(1, attempts + 1):
		guess = input(f"Attempt {turn}: ")

		# Input validation
		while not (len(guess) == 4 and guess.isdigit() and len(set(guess)) == 4):
			print("Invalid guess. Enter 4 unique numbers.")
			guess = input(f"Attempt {turn}: ")

		# Count bulls
		bulls = 0
		for i in range(4):
			if guess[i] == code[i]:
				bulls += 1

		# Count cows
		cows = 0
		for i in range(4):
			if guess[i] in code:
				cows += 1

		# Removes bull count so cows count wrong-places only
		cows -= bulls

		print(f"Bulls: {bulls}. Cows: {cows}.")

		# Win condition
		if bulls == 4:
			print(f"You guessed {guess}, which is the right code!")
			return True
	
	# If the player is out of attempts
	print(f"Sorry, but you failed to guess the right code, which was {code}.")
	return False

puzzles = [
    doorGame,
    passwordGame,
    mathGame,
    numberGame,
    rockPaperScissors,
    codeGame
]

# Keeps original number of puzzles
totalPuzzles = len(puzzles)

# Picks a random puzzle for each puzzle tile
def puzzlePicker():
	if not puzzles:
		return None
	puzzle = randomizer.choice(puzzles)
	return puzzle

#codeGame()