# Maze
dungeonMaze = [ 
    "...xxxxxxxxxx!xxxxx",
    "xx..x!.x!x!......xx",
    "xxx.xx....xx.xxx.!x",
    "x!.....xx....x!..xx",
    "xx.xx!xxxxx!xxxx.ex",
    "xx!xxxxxxxxxxxxxxxx",
    ]

# Checks if there is a wall around the player
def check(newRow, newColumn):
    if dungeonMaze[newRow - 1][newColumn] == "x":
        print("There is a wall above you.")
        return newRow, newColumn
    elif dungeonMaze[newRow + 1][newColumn] == "x":
        print("There is a wall under you.")
        return newRow, newColumn
    elif dungeonMaze[newRow][newColumn - 1] == "x":
        print("There is a wall to the left of you.")
        return newRow, newColumn
    elif dungeonMaze[newRow][newColumn + 1] == "x":
        print("There is a wall to the right of you.")
        return newRow, newColumn

# How will the player move?
def move(playerRow, playerCol, direction):

    # Current position
    newRow = playerRow
    newColumn = playerCol

    # Determines how the player's location changes depending on the direction
    if direction == "up":
        check(newRow, newColumn)
        newRow -= 1
    elif direction == "down":
        check(newRow, newColumn)
        newRow += 1
    elif direction == "left":
        check(newRow, newColumn)
        newColumn -= 1
    elif direction == "right":
        check(newRow, newColumn)
        newColumn += 1
    
    # If the user doesn't enter a direction
    else:
        print(f"You cannot move in {direction}. Move up, down, left, or right. ")

    # Checks if the player is on a wall
    if dungeonMaze[newRow][newColumn] == "x":
        print("You can't be on a wall.")
        return playerRow, playerCol

    # Returns the new location to the variables in the function
    return newRow, newColumn
