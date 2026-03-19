#--- THE DEFINITION ---
def formula(p, r, t, n):
    # Inside here, p, r, t, and n are ALREADY equal 
    # to whatever you "passed" into the function below.
    amount = p * (1 + r/n)**(n * t)
    return amount

#--- THE EXECUTION ---
# This is where we set them equal to something!
my_investment = 1000  # This is 'p'
my_rate = 0.05        # This is 'r'
my_years = 5          # This is 't'
my_frequency = 12     # This is 'n'

# We "Call" the function and send the data in
final_result = formula(my_investment, my_rate, my_years, my_frequency)

print(f"Your total is: ${final_result:.2f}")