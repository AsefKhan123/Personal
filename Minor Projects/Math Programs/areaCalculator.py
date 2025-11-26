def calculateArea():

    # List of valid shapes
    validShapes = ["circle", "quadrilateral", "triangle"]

    # Asks for the shape
    shape = input("What shape do you want to calculate for? ")

    # Normalize case so the checker doesn't give error for no reason
    shape = shape.strip().lower()
    
    # If the shape is valid
    if shape in validShapes:
    
        # To solve for a circle
        if shape == "circle":
            try:
                r = float(input("Enter radius: "))  
                if r <= 0: 
                    print("Radius must be positive.")  
                    return
                area = 3.14159 * r * r
                print(f"Area = {area:.2f}")
            except ValueError:
                print("Invalid input! Please enter a number.") 
        
        # To solve for a rectangle
        elif shape == "quadrilateral":
            try:
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
                if l <= 0 or w <= 0:
                    print("Length and width must be positive.")
                    return
                area = l * w
                print(f"Area = {area:.2f}")
            except ValueError:
                print("Invalid input! Please enter numbers.")
        
        # To solve for a triangle
        elif shape == "triangle":
            try:
                b = float(input("Enter base: "))
                h = float(input("Enter height: "))
                if b <= 0 or h <= 0:
                    print("Base and height must be positive.")
                    return
                area = 0.5 * b * h
                print(f"Area = {area:.2f}")
            except ValueError:
                print("Invalid input! Please enter numbers.")
    
    # If the shape isn't valid
    else:
        print("Shape not supported.")

calculateArea()