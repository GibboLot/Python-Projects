#Base rate
base_rate = float(input("Enter the base rate: "))

#---Calculate buy price---
bank_spread = 0.02
buy_price = base_rate * (1 + bank_spread)

print(f"The buy price is : ${buy_price:.4f}")