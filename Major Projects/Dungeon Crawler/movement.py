# Maze
dungeon_maze = [ 
    "...xxxxxxxxxx!xxxxx",
    "xx..x!.x!x!......xx",
    "xxx.xx....xx.xxx.!x",
    "x!.....xx....x!..xx",
    "xx.xx!xxxxx!xxxx.ex",
    "xx!xxxxxxxxxxxxxxxx",
    ]

# Checks if there is a wall around the player
def check(new_row, new_column):
    if dungeon_maze[new_row - 1][new_column] == "x":
        print("There is a wall above you.")
    elif dungeon_maze[new_row + 1][new_column] == "x":
        print("There is a wall under you.")
    elif dungeon_maze[new_row][new_column - 1] == "x":
        print("There is a wall to the left of you.")
    elif dungeon_maze[new_row][new_column + 1] == "x":
        print("There is a wall to the right of you.")

# How will the player move?
def move(player_row, player_col, direction):

    # Current position
    new_row = player_row
    new_column = player_col

    # Determines how the player's location changes depending on the direction
    if direction == "up":
        check(new_row, new_column)
        new_row -= 1
    elif direction == "down":
        check(new_row, new_column)
        new_row += 1
    elif direction == "left":
        check(new_row, new_column)
        new_column -= 1
    elif direction == "right":
        check(new_row, new_column)
        new_column += 1
    
    # If the user doesn't enter a direction
    else:
        print(f"You cannot move in {direction}. Move up, down, left, or right. ")

    # Checks if the player is on a wall
    if dungeon_maze[new_row][new_column] == "x":
        print("You can't be on a wall.")
        return player_row, player_col

    # Returns the new location to the variables in the function
    return new_row, new_column
