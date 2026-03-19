#Fixed Deposit Interest Predictor
principal = float(input("Enter your Principal: "))
interest = float(input("Enter your annual interest rate: "))
years = int(input("Enter many years of investment: "))

rate_decimal = interest / 100

for year in range(1, years + 1):
    interest_earned = principal * rate_decimal
    principal = principal + interest_earned
    
    print(f"Year{year}: Your balance is ${round(principal, 2)}")