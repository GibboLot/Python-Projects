def formula(p, r, t, n):
    future_value = p * (1 + r/n) ** (n * t)
    return future_value

while True:
    while True:
        try:
            investment = float(input("Enter your principal amount: $"))
            if investment <= 0:
                print("Invalid amount! Please enter an amount more than 0.")
                continue
            break
        except ValueError:
            print("Invalid! Please enter numbers.")

    while True:
        try:
            rate = float(input("Enter the rate of your investment in percentage: %"))
            if rate <= 0:
                print("Invalid rate! Please enter more than 0.")
                continue
            break
        except ValueError:
            print("Invalid! Please enter numbers.")


    while True:
        try:
            frequency = float(input("How many times per year is interest added? (e.g., 12 for monthly): "))
            if frequency <= 0:
                print("Invalid frequency! Please enter more than 0.")
                continue
            break
        except ValueError:
            print("Invalid! Please enter numbers.")

    #---GET AMOUNT OF YEARS FOR INVESTMENT---
    while True:
        try:
            time = float(input("Enter the number of years for the investment: "))
            if time <= 0:
                print("Time must be a positive numbers.")
                continue
            break
        except ValueError:
            print("Invalid! Please enter numbers.")
    
    results = formula(investment ,rate / 100 ,time ,frequency)

    print(f"Your final investment result: ${results:.2f}")

    interest_earned = results - investment

    print("-" * 30)
    print(f"Principal: ${investment:.2f}")
    print(f"Interest Earned: ${interest_earned:.2f}")
    print(f"Final Value: ${results:.2f}")
    print("-" * 30)

    
    again = input("Do you want to run the calculator again? (yes/no): ").lower()
    if again == "yes":
        print("Reloading...\n")
    else:
        print("Thank You for using th calculator. Goodbye!")
        break