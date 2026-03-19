#A Python script that reads a list of your daily spends (e.g., "Food: 10", "Transport: 5") and tells you exactly where your money went at the end of the month.

#import for date and time
from datetime import datetime

#---User's expense list---
expenses_in_day = []

#---Set Budget---
while True:
    try:
        budget = float(input("Enter your Budget of the day: "))
        if budget < 0:
            print("Invalid Budget! PLease enter more than $0.")
            continue
        else:
            break
    
    except ValueError:
        print("Invalid input. Enter the number of your budget.")

#---Collection of expenses_in_day list---
while True:
    name = input("Enter expense name (if finish type done): ")

    if name.lower() == "done":
        if len(expenses_in_day) == 0:
            print("No expenses are recorded today.")
            continue
        else:
            break
    
    if name.isnumeric():
        print("Ivalid name! Use word, not number.")
        continue

    while True:
        try:
            amount = float(input(f"Enter the amount of {name}: "))
        
            if amount < 0:
                print("Invalid amount! Amount cannot be negative.")
                continue
        
            expenses_in_day.append({"Item":name.capitalize(), "amount":amount})
            break

        except ValueError:
            print("Invalid amount. Please enter a number")

total = sum(item['amount'] for item in expenses_in_day)
print(f"Total expenses: ${total:.2f}")

#---Breakdown of Expenses of the Day---
print("Your Daily Expenses Summary")

now = datetime.now()
formatted_time = now.strftime("%I:%M%p")
just_date = now.date()
print(f"Time:{formatted_time} Date:{just_date}")

for item in expenses_in_day:
    print(f"{item['Item']}: ${item['amount']:.2f}")

#---Verdict---
if budget ==0:
    if total > 0:
        print(f"oof! You have a budget of $0 but you spent ${total}.")
    else:
        print("Nice! You have spent $0 with a $0 budget.")
elif total > budget:
    print(f"You have exceeded your budget ${total - budget:.2f}")
elif total == budget:
    print("Nice! You have spent within your Budget.")
else:
    print(f"Nice! You have ${budget - total:.2f} left in your budget")