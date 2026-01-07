import pandas as pd
import numpy as np

# ----------------------------
# Loan scenarios
# ----------------------------
loan_amounts = [500000, 1000000, 2000000]  # Loan amounts
interest_rates = [7.0, 8.5, 10.0]          # Annual interest rates
tenures = [10, 20, 30]                     # Tenure in years

data = []

for loan in loan_amounts:
    for rate in interest_rates:
        for tenure in tenures:
            monthly_rate = rate / (12 * 100)
            months = tenure * 12

            emi = (loan * monthly_rate * (1 + monthly_rate) ** months) / \
                  ((1 + monthly_rate) ** months - 1)

            total_payment = emi * months
            total_interest = total_payment - loan

            data.append([
                loan, rate, tenure, round(emi, 2),
                round(total_interest, 2),
                round(total_payment, 2)
            ])

df = pd.DataFrame(
    data,
    columns=[
        "LoanAmount",
        "InterestRate",
        "TenureYears",
        "EMI",
        "TotalInterest",
        "TotalPayment"
    ]
)

# Save data
import os

# Create data folder if it doesn't exist
os.makedirs("data", exist_ok=True)

# Save data
df.to_csv("data/loan_scenarios.csv", index=False)

print("✅ Loan scenarios data created successfully!")
print(df.head())
