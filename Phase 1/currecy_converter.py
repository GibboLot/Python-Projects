# This is a mini currency converter project with these currencies USD — US Dollar, SGD — Singapore Dollar, EUR — Euro, GBP — British Pound, JPY — Japanese Yen, AUD — Australian Dollar, CAD — Canadian Dollar, CNY — Chinese Yuan, KRW — South Korean Won, MYR — Malaysian Ringgit

#---Telling users currencies availbale to convert---
print("Supported currencies:\n"
"USD — US Dollar \n"
"SGD — Singapore Dollar \n"
"EUR — Euro \n"
"GBP — British Pound \n"
"JPY — Japanese Yen \n"
"AUD — Australian Dollar \n"
"CAD — Canadian Dollar \n"
"CNY — Chinese Yuan \n"
"KRW — South Korean Won \n"
"MYR — Malaysian \n")

#---The Rates---
usd_rates = {
    "USD": 1.0,
    "SGD": 1.2726,
    "EUR": 0.9309,
    "GBP": 0.7814,
    "JPY": 148.77,
    "AUD": 1.4025,
    "CAD": 1.2600,
    "CNY": 6.8761,
    "KRW": 1429.50,
    "MYR": 3.9200,
}

#---History of user's conversion---
history = []

while True:
    
    #---Enter base(convert from) currency---
    while True:
        base_currency = input("Enter the currency you want to convert from: ").upper()
        if base_currency not in usd_rates:
            print("Please enter the currencies mentioned above.")
            continue
        break

    #---Enter target(convert to) currency---
    while True:
        target_currency = input("Enter the currency you want to convert to: ").upper()
        if target_currency not in usd_rates:
            print("Please enter the currencies mentioned above.")
            continue
        break

    #---How much the user wants to convert---
    while True:
        try:
            amount_of_currency = float(input("Enter how much you are converting: "))
            if amount_of_currency <= 0:
                print("Invalid input! Please enter more than 0.")
                continue
            break
        
        except ValueError:
            print("Invalid input! Please enter numbers not alphabets.")
            continue

    #---Conversion---
    conversion_rate = usd_rates[target_currency] / usd_rates[base_currency]
    result = amount_of_currency * conversion_rate

    entry = f"{amount_of_currency:,.2f} {base_currency} = {result:,.2f} {target_currency}"
    history.append(entry)

    print("--- The result is ---")
    print(entry)

    #---Askiing user of they want to convert more currency---
    again = input("Do you want to convert more? yes/no: ").lower() 
    if again == "yes":
        continue
    else:
        break

print("\n" + "=" * 30)
print("FINAL CONVERSION HISTORY")
print("-" * 30)

# This meets Requirement 35 & 36 by logging the session to a list [cite: 35, 36]
for record in history:
    print(f"• {record}")

print("=" * 30)
print("Thank you for using the converter!")