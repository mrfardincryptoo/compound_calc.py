def calculate_compound_interest(principal, rate, periods, time):
    # Formula: A = P(1 + r/n)^(nt)
    amount = principal * (1 + (rate / periods)) ** (periods * time)
    return amount

# Example: 1000$ at 12% APR, compounded monthly for 2 years
final_value = calculate_compound_interest(1000, 0.12, 12, 2)
print(f"Projected Value after 2 years: ${final_value:.2f}")
