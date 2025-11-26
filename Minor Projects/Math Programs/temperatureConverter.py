def convertTemperature():

    # List of valid scales
    validScales = ["Kelvin", "Fahrenheit", "Celsius"]

    # Asks how the temperature should be converted
    currentScale = input("What scale do you want to convert from? ")
    targetScale = input("What scale do you want to convert to? ")
    
    while True:

        # Checks if the scales are valid by checking if they are in the validScales list
        if currentScale.capitalize() not in validScales and targetScale.capitalize() not in validScales:
            print("Invalid scales. Please enter valid scales.")
            currentScale = input("What scale do you want to convert from? ")
            targetScale = input("What scale do you want to convert to? ")
        
        # If both scales are valid
        else:

            # Asks for the temperature     
            temperature = float(input("What temperature do you want to convert? "))

            # Performs one of the six possible conversions
            if currentScale == "Celsius" and targetScale == "Fahrenheit":
                C = temperature
                F = (C * 1.8) + 32
                print(f"{C} degrees Celsius is {F} degrees Fahrenheit")
                return
            elif currentScale == "Celsius" and targetScale == "Kelvin":
                C = temperature
                K = C + 273.15
                print(f"{C} degrees Celsius is {K} degrees Kelvin")
                return
            elif currentScale == "Fahrenheit" and targetScale == "Celsius":
                F = temperature
                C = (F - 32) / 1.8
                print(f"{F} degrees Fahrenheit is {C} degrees Celsius")
                return
            elif currentScale == "Fahrenheit" and targetScale == "Kelvin":
                F = temperature
                K = (F - 32) / 1.8 + 273.15
                print(f"{F} degrees Fahrenheit is {K} degrees Kelvin")
                return
            elif currentScale == "Kelvin" and targetScale == "Celsius":
                K = temperature
                C = K - 273.15
                print(f"{K} degrees Kelvin is {C} degrees Celsius")
                return
            else:
                K = temperature
                F = (K - 273.15) * 1.8 + 32
                print(f"{K} degrees Kelvin is {F} degrees Fahrenheit")
                return

convertTemperature()