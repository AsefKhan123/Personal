# Imports the minigames for the puzzle
import minigames as minigame

# Imports the maze and movement functions
import movement

# Imports the screen clearer
import os as OS

# Story
print("You wake up in a dark cavern and see a maze. A mysterious but calm voice tells you to escape the maze to save your life.")

player_row = 0
player_col = 0

collectedKeys = 0
requiredKeys = minigame.totalPuzzles

print(f"You sense {requiredKeys} mysterious trials hidden in the maze...")

while True:
    current_tile = movement.dungeon_maze[player_row][player_col]

    # Exit logic 
    if current_tile == "e":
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
    if current_tile == "!":
        OS.system("clear")
        print("You triggered a mysterious puzzle!")

        puzzle = minigame.puzzlePicker()
        if puzzle is None:
            print("But nothing happens this time.")
        else:
            solved = puzzle()
            if solved:
                collectedKeys += 1

                # Remove puzzle only after success
                minigame.puzzles.remove(puzzle)
                print(f"You earned a key! ({collectedKeys}/{requiredKeys})")
            
            # Clear the ! tile after puzzle solved
            row = movement.dungeon_maze[player_row]
            movement.dungeon_maze[player_row] = row[:player_col] + "." + row[player_col+1:]
    
    # Player movement
    direction = input("Which direction do you go? Up, down, left or right? ").lower()
    print()
    player_row, player_col = movement.move(player_row, player_col, direction)

    # Prints the new location
    OS.system("clear")
    print(f"New row: {player_row}.")
    print(f"New column: {player_col}.")
