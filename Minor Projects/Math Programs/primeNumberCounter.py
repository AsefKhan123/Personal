import math

# Checks whether a given number is prime or not
def checkPrimality(num):

    # Searches for a number between 2 and the limit's square root that cleanly divides the limit 
    for i in range(2, int(math.sqrt(num) + 1)):
        if num % i == 0:
            return False
    
    # If no number between 2 and the limit's square root can cleanly divide the limit
    return True

# Prints all primes between 2 and the user-given limit
def countPrimeNumbers():
    
    # Stores all of the prime numbers
    primes = []

    # Checks if the number is an integer
    while True:
        try:
            limit = int(input("Enter a number to check up to. "))

            # Checks if the search is possible
            if limit == 1 or limit == 0:
                print(f"{limit} cannot be a prime number because it has one factor. Prime numbers must have 2 factors.")
                print("Prime numbers are counted from 2.")
            
            # Checks for negative numbers
            elif limit < 0:
                print(f"{limit} cannot be a prime number because negative numbers cannot be prime. ")
                print("Prime numbers are counted from 2.")
            
            # If the input is valid for use
            else:
                break

        # If the input isn't an integer
        except ValueError:
            print("Only positive integers can be counted as prime or not prime.")
    
    # Searches between 2 and the limit to for primes
    for num in range(2, limit + 1):
        if checkPrimality(num):
            primes.append(num)
    
    # Prints how many primes there are
    print(f"The {len(primes)} prime numbers between 2 and {limit} are:")
    for x in range(0, len(primes)):
        print(f"{x + 1}. {primes[x]}")

    return primes, len(primes)

countPrimeNumbers()
