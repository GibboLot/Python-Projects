
while True:
    try:
        bill = float(input("Enter the bill amount: "))
        if bill <= 0:
            print("Invalid amount! Enter an amount more than 0.")
            continue
    except ValueError:
        print("Invalid input! Please enter a the bill amount.")
        continue

    while True:
        try:
            people = int(input("Enter the amount people in the group: "))
            if people <= 0:
                print("Invalid! Please enter more than 0.")
                continue
        except ValueError:
            print("Invalid input! Please enter in numbers.")
            continue

        service_charge = bill * 0.10
        subtotal = bill + service_charge
        GST = subtotal * 0.09
        total = subtotal + GST
        divided_cost = total / people

        print(f"The Total Bill is ${total:.2f}")
        print("-" * 30)
        print(f"After the split, each person pays ${divided_cost:.2f}")
        break
    break