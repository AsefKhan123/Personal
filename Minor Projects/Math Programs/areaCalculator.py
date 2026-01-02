import math

def calculateArea():

    # Valid shapes
    validShapes = ["circle", "rectangle", "parallelogram", "triangle"]
    
    # Asks for the shape
    while True:
        try:
            shape = str(input("What shape do you want to calculate for? "))
            
            # Normalize case so the checker doesn't give error for incorrect case
            shape = shape.strip().lower()

            # If the shape wasn't supported
            if shape not in validShapes:
                print("You entered an unsupported shape.")

            # If the input is valid
            else:
                break
            
        # If the user didn't enter a string
        except ValueError:
            print("You entered an unsupported shape.")

    shape = shape.strip().lower()
    print(f"Calculating for a {shape}.")
    
    # To solve for a circle
    if shape == "circle":
        while True:
            try:
                r = float(input("Enter radius: "))  
                
                # If the user entered a negative number
                if r <= 0: 
                    print("Radius must be positive.")  
                    r = float(input("Enter radius: "))

                # If the input is valid
                else:
                    area = math.pi * r * r
                    print(f"Area = {area:.2f}")
                    return area
            
            # If the user didn't enter a number
            except ValueError:
                print("Invalid input! Please enter a number.")
        
    # To solve for a rectangle
    elif shape == "rectangle" or shape == "parallelogram":
        while True:
            try:
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
                
                # If the user entered a negative number
                if l <= 0 or w <= 0:
                    print("Length and width must be positive.")
                    l = float(input("Enter length: "))
                    w = float(input("Enter width: "))

                # If the input is valid
                else:
                    area = l * w
                    print(f"Area = {area:.2f}")
                    return area
            
            # If the user didn't enter a number
            except ValueError:
                print("Invalid input! Please enter numbers.")
        
    # To solve for a triangle
    elif shape == "triangle":
        while True:
            try:
                b = float(input("Enter base: "))
                h = float(input("Enter height: "))
                
                # If the user entered a negative number
                if b <= 0 or h <= 0:
                    print("Base and height must be positive.")

                # If the input is valid
                else:
                    area = 0.5 * b * h
                    print(f"Area = {area:.2f}")
                    return area

            # If the user didn't enter a number
            except ValueError:
                print("Invalid input! Please enter numbers.")

calculateArea()
