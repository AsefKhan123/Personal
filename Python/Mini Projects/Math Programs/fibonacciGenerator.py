def generateFibonacci():
    
    # Necessary constants, like the last two numbers and how high the sequence should go
    lastNum = 1
    secondToLastNum = 0
    times = 0
    tempNum = 0

    # The array that holds the sequence
    fibonacciNums = []

    # Validating the input
    while True:
        try:
            limit = int(input("How high do you want to go? "))
        
        # If the user entered invalid inputs
        except ValueError:
            print("That isn't a valid limit. Please try again.")

        # If the user entered a negative number
        if limit <= 0:
            print(f"The limit of {limit} is impossible. Please try again.")
        
        else:
            break
    
    # Generating each number in the sequence up to the given limit
    while times < limit:
        tempNum = lastNum
        lastNum = secondToLastNum
        secondToLastNum = tempNum + secondToLastNum
        fibonacciNums.append(lastNum)
        times += 1
    
    # Printing the array
    print(*fibonacciNums, sep = ", ")
    return fibonacciNums

generateFibonacci()
