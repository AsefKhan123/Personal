def calculateBMI():
    
    # Input validation
    try:
        weight = float(input("What is your weight in kilograms? "))
        height = float(input("What is your height in meters? "))
    
        # If the user provided negative numbers
        while weight < 0 or height < 0:
            print("You must enter positive numbers. ")
            weight = float(input("What is your weight in kilograms? "))
            height = float(input("What is your height in meters? "))
    
    # If the user provided non-numeric inputs
    except ValueError:
        print("You must enter numbers.")
        weight = float(input("What is your weight in kilograms? "))
        height = float(input("What is your height in meters? "))
    
    # Calculates the BMI
    BMI = weight / (height ** 2)

    # Determines what category your BMI puts you in
    if BMI < 18.5:
        print(f"Your BMI of approximately {BMI:.1f} puts you in the Underweight category.")
        return BMI
    elif 18.5 < BMI < 24.9:
        print(f"Your BMI of approximately {BMI:.1f} puts you in the Healthy category.")
        return BMI
    elif 25 < BMI < 29.9:
        print(f"Your BMI of approximately {BMI:.1f} puts you in the Overweight category.")
        return BMI
    else:
        print(f"Your BMI of approximately {BMI:.1f} puts you in the Obese category.")
        return BMI

calculateBMI()
