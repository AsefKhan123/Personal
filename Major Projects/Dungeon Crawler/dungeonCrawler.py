# Imports the puzzles for the maze
import minigames as minigame

# Imports the movement function
import movement

# Imports display cleaner
import os as OS

# Story
print("You wake up in a dark cavern and see a maze. A mysterious but calm voice tells you to escape the maze to save your life.")

# Player's starting point
player_row = 0
player_col = 0

# Checks if the player escaped
while movement.dungeon_maze[player_row][player_col] != "e":
  direction = input("Which direction do you go? Up, down, left or right? ")
  print()
  player_row, player_col = movement.move(player_row, player_col, direction)
  OS.system("clear")
  print(f"New row: {player_row}.")
  print(f"New column: {player_col}.")

print("You escaped the maze!")
