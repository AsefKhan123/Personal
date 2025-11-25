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
		screen.system("clear")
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
	while int(guess) != ans:
		screen.system("clear")
		guess = input(f"Solve: ({a} {op} {b}) * {c} = ").strip()

	print("You got it right. The voice allows you to move on and continue exploring the maze.")
	screen.system("clear")

# Palindrome game
def palindromeGame():
	# Normalize case so the checker doesn't worry about case
	text = input("Enter a word: ").upper().upper()
	
	# Keep only alphanumeric characters, so no spaces or punctuation
	cleaned = ''
	for char in text:
		if char.isalnum():
			cleaned += char
	
	# Handle edge case of empty string
	if not cleaned:
		return False
	
	# Compare with reversed string to see if they match both ways
	if cleaned == cleaned[::-1]:
		print("This is a palindrome.")
	else:
		print("This is not a palindrome.")

# Number guessing game
def numberGame():
	target = randomizer.randint(1, 100)
	try:
		guess = int(input("Guess here: "))
	except ValueError:
		print("Not a number. Guess again")
		guess = int(input("Guess here: "))

	# Run while the user hasn't guessed the target
	while guess != target:
		try:
			# If the user guessed too high
			if guess > target:
				print("Too high. Guess lower.")
				guess = int(input("Guess here: "))
			
			# If the user guessed too low
			elif guess < target:
				print("Too low. Guess higher.")
				guess = int(input("Guess here: "))

		# If the user didn't guess an integer
		except ValueError:
			print("You didn't guess a whole number.")
			guess = int(input("Guess here: "))

	# If the user guessed the right number
	print("You guessed the right number!")

# Rock, paper, scissors
def rockPaperScissors():
	list = ["rock", "paper", "scissors"]
	
	# Randomly picks a choice
	computer = randomizer.choice(list)
	print("Win, Lose and Draw will be declared from the computer's POV.")
	
	# Asks the user's choice
	user = input("What move do you play? ")
	user = user.lower()

	# If the user picked rock
	if user == "rock":
		if computer == "rock":
			return "Draw"
		elif computer == "paper":
			return "Lose"
		elif computer == "scissors":
			return "Win"
	
	# If the user picked paper
	elif user == "paper":
		if computer == "rock":
			return "Win"
		elif computer == "paper":
			return "Draw"
		elif computer == "scissors":
			return "Lose"
	
	# If the user picked scissors
	elif user == "scissors":
		if computer == "rock":
			return "Lose"
		elif computer == "paper":
			return "Win"
		elif computer == "scissors":
			return "Draw"
	
	# If the user's choice was invalid
	else:
		return "Invalid choice. Computer auto-wins"

print(rockPaperScissors())