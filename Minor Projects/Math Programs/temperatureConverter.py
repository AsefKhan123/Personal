def convertTemperature():

    # List of valid scales
    validScales = ["Kelvin", "Fahrenheit", "Celsius"]

    # Asks how the temperature should be converted
    currentScale = input("What scale do you want to convert from? ")
    targetScale = input("What scale do you want to convert to? ")
    
    # Checks if the user entered valid scales
    while currentScale.capitalize() not in validScales and targetScale.capitalize() not in validScales:
        print("Invalid scales. Please enter valid scales.")
        currentScale = input("What scale do you want to convert from? ")
        targetScale = input("What scale do you want to convert to? ")
        
    # Asks for the temperature     
    temperature = float(input("What temperature do you want to convert? "))

    # Performs one of the six possible conversions
    if currentScale == "Celsius" and targetScale == "Fahrenheit":
        C = temperature
        F = (C * 1.8) + 32
        print(f"{C:.0f} degrees Celsius is {F:.0f} degrees Fahrenheit")
        return
    elif currentScale == "Celsius" and targetScale == "Kelvin":
        C = temperature
        K = C + 273.15
        print(f"{C:.0f} degrees Celsius is {K:.0f} degrees Kelvin")
        return
    elif currentScale == "Fahrenheit" and targetScale == "Celsius":
        F = temperature
        C = (F - 32) / 1.8
        print(f"{F:.0f} degrees Fahrenheit is {C:.0f} degrees Celsius")
        return
    elif currentScale == "Fahrenheit" and targetScale == "Kelvin":
        F = temperature
        K = (F - 32) / 1.8 + 273.15
        print(f"{F:.0f} degrees Fahrenheit is {K:.0f} degrees Kelvin")
        return
    elif currentScale == "Kelvin" and targetScale == "Celsius":
        K = temperature
        C = K - 273.15
        print(f"{K:.0f} degrees Kelvin is {C:.0f} degrees Celsius")
        return
    elif currentScale == "Kelvin" and targetScale == "Fahrenheit":
        K = temperature
        F = (K - 273.15) * 1.8 + 32
        print(f"{K:.0f} degrees Kelvin is {F:.0f} degrees Fahrenheit")
        return

convertTemperature()