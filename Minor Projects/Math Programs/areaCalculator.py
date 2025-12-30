import math

def calculateArea():

    # Valid shapes
    validShapes = ["circle", "rectangle", "parallelogram", "triangle"]
    
    # Asks for the shape
    shape = input("What shape do you want to calculate for? ")

    # Normalize case so the checker doesn't give error for no reason
    shape = shape.strip().lower()

    # Reprompts the user until it gets a valid shape
    while shape not in validShapes:
        shape = input(f"{shape} isn't a valid shape. Please enter another shape here. ")

    shape = shape.strip().lower()
    print(f"Calculating for a {shape}.")
    
    # To solve for a circle
    if shape == "circle":
        try:
            r = float(input("Enter radius: "))  
            if r <= 0: 
                print("Radius must be positive.")  
                r = float(input("Enter radius: "))  
            area = math.pi * r * r
            print(f"Area = {area:.2f}")
            return area
        except ValueError:
            print("Invalid input! Please enter a number.")
            r = float(input("Enter radius: "))  
        
    # To solve for a rectangle
    elif shape == "rectangle" or shape == "parallelogram":
        try:
            l = float(input("Enter length: "))
            w = float(input("Enter width: "))
            while l <= 0 or w <= 0:
                print("Length and width must be positive.")
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
            area = l * w
            print(f"Area = {area:.2f}")
            return area
        except ValueError:
            print("Invalid input! Please enter numbers.")
            l = float(input("Enter length: "))
            w = float(input("Enter width: "))
        
    # To solve for a triangle
    elif shape == "triangle":
        try:
            b = float(input("Enter base: "))
            h = float(input("Enter height: "))
            while b <= 0 or h <= 0:
                print("Base and height must be positive.")
                b = float(input("Enter base: "))
                h = float(input("Enter height: "))
            area = 0.5 * b * h
            print(f"Area = {area:.2f}")
            return area
        except ValueError:
            print("Invalid input! Please enter numbers.")
            b = float(input("Enter base: "))
            h = float(input("Enter height: "))

calculateArea()
