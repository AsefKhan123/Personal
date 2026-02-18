def splitBill():

    # Gathering the inputs
    while True:
        try:
            bill = float(input("What is the pre-tip bill? "))
            tipPercent = float(input("What is the tip percentage? (Enter as a regular number. The function will convert it to a percentage) "))
            people = int(input("How many people are there? "))

            if people == 1:
                print("There has to be multiple people.")

        except ValueError:
            print("Those are invalid numbers. Please try again.")

        else:
            break
    
    # Calculating the total tip, tip bill and the even split among the group
    totalTip = bill * (tipPercent / 100)
    newBill = bill + totalTip
    splitBill = newBill / people

    print(f"Total tip: ${totalTip:.2f}")
    print(f"Post-tip bill: ${newBill:.2f}")
    print(f"Amount per person: ${splitBill:.2f}")

    return newBill, splitBill

splitBill()
