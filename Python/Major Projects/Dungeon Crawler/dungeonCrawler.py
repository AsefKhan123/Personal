# Imports the minigames for the puzzle
import minigames as minigame

# Imports the maze and movement functions
import movement

# Imports the screen clearer
import os as OS

# Imports the sleep function as pause
from time import sleep as pause

# Imports a random number generator
from random import randint as randomNum

# Story
print("You wake up in a dark cavern and see a maze. A mysterious but calm voice tells you to escape the maze to save your life.")

playerRow = 0
playerCol = 0

collectedKeys = 0
requiredKeys = minigame.totalPuzzles

print(f"The voice tells you that you need to beat {requiredKeys} mysterious trials hidden in the maze and get their keys.")

while True:
    currentTile = movement.dungeonMaze[playerRow][playerCol]

    # Exit logic 
    if currentTile == "e":
        if collectedKeys == requiredKeys:
            print("The voice congratulates you on beating the dungeon and allows you to leave.")
            break
        
        # If the player doesn't have all the keys
        else:
            if requiredKeys - collectedKeys == 1:
                print("The exit is sealed. The voice informs you that you still need 1 key.")
            else:
                print(f"The exit is sealed. The voice informs you that you still need {requiredKeys - collectedKeys} keys.")

    # Puzzle trigger
    if currentTile == "!":
        OS.system("clear")
        print("You triggered a mysterious puzzle!")

        puzzle = minigame.puzzlePicker()
        solved = puzzle()
        
        # If the puzzle was beaten, collect a key
        if solved:
            collectedKeys += 1

            # Remove puzzle only after success
            minigame.puzzles.remove(puzzle)
            print(f"You earned a key! ({collectedKeys}/{requiredKeys})")

            pause(1)
            OS.system("clear")
            
            # Clear the ! tile after puzzle solved
            row = movement.dungeonMaze[playerRow]
            movement.dungeonMaze[playerRow] = row[:playerCol] + "." + row[playerCol + 1:]
        
        # If the puzzle wasn't beaten, put the player in a random location
        else:
            print("The voice inform you that you failed to beat the puzzle. It sends you to a random tile.")

            # The player will be placed in a random location
            playerCol = randomNum(0, len(movement.dungeonMaze[0]))
            playerRow = randomNum(0, len(movement.dungeonMaze))

            while True:
                if movement.dungeonMaze[playerRow][playerCol] == "x":
                    playerCol = randomNum(0, len(movement.dungeonMaze))
                    playerRow = randomNum(0, len(movement.dungeonMaze))
                else:
                    break
    
    # Player movement
    direction = input("Which direction do you go? Up, down, left or right? ").lower()
    print()
    playerRow, playerCol = movement.move(playerRow, playerCol, direction)
    pause(1)

    # Prints the new location
    OS.system("clear")
    print(f"New row: {playerRow}.")
    print(f"New column: {playerCol}.")
