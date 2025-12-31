def convertTemperature():

    # List of valid scales
    validScales = ["Kelvin", "Fahrenheit", "Celsius"]
    
    # Checks if the user entered valid scales
    while True:

        # Asks how the temperature should be converted
        currentScale = input("What scale do you want to convert from? ")
        targetScale = input("What scale do you want to convert to? ")

        # If either scalse isn't in validScales
        if currentScale.capitalize() not in validScales or targetScale.capitalize() not in validScales:
            print("Invalid scales. Please enter valid scales.")
        
        # If the scales are equal
        elif currentScale.capitalize() == targetScale.capitalize():
            print("Both scales are the same. Please pick two different scales.")

        # If both scales are valid for use
        else:
            break

    # Asks for the temperature
    while True:
        try: 
            temperature = float(input("What temperature do you want to convert? "))
        
        # If the user didn't enter a number
        except ValueError:
            print("That isn't a valid temperature.")
        
        # If the input is valid
        else:
            break

    # Performs one of the six possible conversions
    if currentScale == "Celsius" and targetScale == "Fahrenheit":
        C = temperature
        F = (C * 1.8) + 32
        print(f"{C} degrees Celsius is {F:.0f} degrees Fahrenheit")
        return F
    elif currentScale == "Celsius" and targetScale == "Kelvin":
        C = temperature
        K = C + 273.15
        print(f"{C} degrees Celsius is {K:.0f} degrees Kelvin")
        return K
    elif currentScale == "Fahrenheit" and targetScale == "Celsius":
        F = temperature
        C = (F - 32) / 1.8
        print(f"{F} degrees Fahrenheit is {C:.0f} degrees Celsius")
        return C
    elif currentScale == "Fahrenheit" and targetScale == "Kelvin":
        F = temperature
        K = (F - 32) / 1.8 + 273.15
        print(f"{F} degrees Fahrenheit is {K:.0f} degrees Kelvin")
        return K
    elif currentScale == "Kelvin" and targetScale == "Celsius":
        K = temperature
        C = K - 273.15
        print(f"{K} degrees Kelvin is {C:.0f} degrees Celsius")
        return C
    elif currentScale == "Kelvin" and targetScale == "Fahrenheit":
        K = temperature
        F = (K - 273.15) * 1.8 + 32
        print(f"{K} degrees Kelvin is {F:.0f} degrees Fahrenheit")
        return F

convertTemperature()
