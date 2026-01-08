import math

def calculateArea():

    # Valid shapes
    validShapes = ["circle", "rectangle", "parallelogram", "triangle"]
    
    # Asks for the shape
    while True:
        try:
            shape = str(input("What shape do you want to calculate for? "))
            
            shape = shape.strip().lower()

            # If the shape wasn't supported
            if shape not in validShapes:
                print("You entered an unsupported shape.")

            else:
                break
            
        except ValueError:
            print("You entered an unsupported shape.")

    shape = shape.strip().lower()
    print(f"Calculating for a {shape}.")
    
    # To solve for a circle
    if shape == "circle":
        while True:
            try:
                r = float(input("Enter radius: "))  
                
                if r <= 0: 
                    print("Radius must be positive.")  
                    r = float(input("Enter radius: "))

                else:
                    area = math.pi * r * r
                    print(f"Area = {area:.2f}")
                    return area
            
            except ValueError:
                print("Invalid input! Please enter a number.")
        
    # To solve for a rectangle
    elif shape == "rectangle" or shape == "parallelogram":
        while True:
            try:
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
                
                if l <= 0 or w <= 0:
                    print("Length and width must be positive.")
                    l = float(input("Enter length: "))
                    w = float(input("Enter width: "))

                else:
                    area = l * w
                    print(f"Area = {area:.2f}")
                    return area
            
            except ValueError:
                print("Invalid input! Please enter numbers.")
        
    # To solve for a triangle
    elif shape == "triangle":
        while True:
            try:
                b = float(input("Enter base: "))
                h = float(input("Enter height: "))
                
                if b <= 0 or h <= 0:
                    print("Base and height must be positive.")

                else:
                    area = 0.5 * b * h
                    print(f"Area = {area:.2f}")
                    return area

            except ValueError:
                print("Invalid input! Please enter numbers.")

calculateArea()
