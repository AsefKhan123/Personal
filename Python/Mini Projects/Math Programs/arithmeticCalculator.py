from math import log
from decimal import Decimal, ROUND_HALF_UP, getcontext, MAX_PREC

getcontext().prec = MAX_PREC

# Rounds up the result
def roundUp(number, places):
    number = str(number)
    if places <= -1 and isinstance(places, int):
        target = Decimal('1')
    else:
        target = Decimal('0.' + '0' * (places + 1))
    return Decimal(number).quantize(target, rounding=ROUND_HALF_UP)

# Adds a & b and rounds to c-th place and returns the result
def add(a, b):
    #print(f"{a} + {b} = {num}")
    num = a + b
    if num.is_integer():
        return int(num)
    else:
        return num

# Subtracts a & b and rounds to c-th place and returns the result
def subtract(a, b, c):
    #print(f"{a} - {b} = {num}")
    num = a - b
    if num.is_integer():
        return int(num)
    else:
        return roundUp(num, c)
    
# Multiplies a & b, rounds it by sum of digits behind the decimal point of each number and returns the result.
def multiply(a, b):
    #print(f"{a} * {b} = {num}")
    num = a * b
    counterA = 0
    counterB = 0
    
    if isinstance(a, float):
        counterA = str(a)[::-1].find('.')
        
        for x in range(1, counterA + 1):
            a *= 10
        a = int(a)
    
    if isinstance(b, float):
        counterB = str(b)[::-1].find('.')

        for x in range(1, counterB + 1):
            b *= 10
        b = int(b)
    
    num = roundUp((a * b) / (10 ** (counterA + counterB)), (counterA + counterB - 1))
    return num

# Divides a & b and rounds to c-th place and returns the result
def divide(a, b):
    #print(f"{a} / {b} = {num}")
    num = a / b
    if isinstance(num, int) or num.is_integer():
        return int(num)
    elif int(num) + 0.5 > num or int(num) + 0.5 < num:
        return int(num) + 1
    else:
        return num

# Powers a to b and rounds to c-th place and returns the result
def power(a, b, c):
    #print(f"{a} ^ {b} = {a ** b}")
    num = a ** b
    if isinstance(num, int) or num.is_integer():
        return int(num)
    else:
        return roundUp(num, c)

# Roots a to b and rounds to c-th place and returns the result
def root(a, b, c):
    #print(f"{a}√{b} ≈ {num}")
    num = b ** (1/a)
    if isinstance(num, int) or num.is_integer():
        return int(num)
    else:
        return roundUp(num, c)

# Finds the remainder of a / b and rounds it to c-th place and returns the result
def modulo(a, b, c):
    #print(f"{a} % {b} = {a % b}")
    num = a % b
    if isinstance(num, int) or num.is_integer():
        return num
    else:
        return roundUp(num, c)

# Multiplies all numbers between 1 and a and returns the result  
def factorial(a):
    #print(f"{a}! = {num}")
    num = 1
    for x in range(1, a + 1):
        num *= x
        
    return num

# Finds x in a ^ x = b and rounds to c-th place and returns the result
def logarithm(a, b, c):
    #print(f"log{a}({b}) ≈ {num}")
    num = log(a, b)
    if isinstance(num, int) or num.is_integer():
        return int(num)
    else:
        return roundUp(num, c)

print(divide(534.45, 10))
print(534.45 / 10)
print(divide(534.45, 5))
print(534.45 / 5)

app = "≈"
lessThanEqual = "≤"
super = "\u00b2"