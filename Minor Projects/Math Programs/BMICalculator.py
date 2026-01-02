def calculateBMI():
    
    # Validates and calculates the BMI
    while True:
        try:
            weight = float(input("What is your weight in kilograms? "))
            height = float(input("What is your height in meters? "))
            BMI = weight / (height ** 2)
        
            # If the user provided negative numbers
            if weight < 0 or height < 0:
                print("You must enter positive numbers. ")
            
            # If the inputs are valid for use
            else:
                break
        
        # If the user entered 0 as their height    
        except ZeroDivisionError:
            print("0 cannot be a valid height.")
            
        # If the user provided non-numeric inputs
        except ValueError:
            print("You must enter numbers.")
            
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
