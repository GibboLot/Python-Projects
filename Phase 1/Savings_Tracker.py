#This is a simple savings tracker with python

#---Get Goal---
while True:
    goal = str(input("Enter your goal item: ")).capitalize()
    if len(goal) <= 0:
        print("Please enter soemthing.")
        continue
    elif goal.isdigit():
        print("Invalid input! Please enter words.")
        continue
    break
    
#---Get Target Amount for Goal---
while True:
    try:
        target_amount = float(input("Enter amount: "))
        if target_amount <= 0:
            print("Invalid amount! Enter an amount more than 0.")
            continue
        else:
            break
    except ValueError:
        print("Invalid input! Please enter numbers.")

#---Get Current Savings---
while True:
    try:
        current_savings = float(input("Enter your savings amount: "))
        if current_savings <= 0:
            print("Invalid amount! Enter an amount more than 0.")
            continue
        break
    except ValueError:
        print("Invalid input! Please enter numbers.")

amt_need = target_amount - current_savings

if amt_need <= 0:
    print(f"🌟You have already reached your goal for the {goal}")
else:
    
    #---Get how many months to reach goal---
    while True:
        try:
            months = float(input("Enter how many months to reach the goal: "))
            if months <= 0:
                print("Invalid amount! Enter an amount more than 0.")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter numbers.")

#---CALCULATION---
    mthly_saving_needed = amt_need / months
    print("-" * 30)
    print(f"🎯 Goal item: {goal}")
    print(f"💰 Total Remaining: ${amt_need:.2f}")
    print(f"📆 Monthly Savings Needed: ${mthly_saving_needed:.2f}")
    print("-" * 30)