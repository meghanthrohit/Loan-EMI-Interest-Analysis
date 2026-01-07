import pandas as pd
import numpy as np

# ----------------------------
# Loan parameters
# ----------------------------
loan_amount = 1000000       # 10 lakh
interest_rate = 8.0         # annual %
tenure_years = 20
prepayment_amount = 50000   # extra paid in year 1

# ----------------------------
# EMI calculation
# ----------------------------
monthly_rate = interest_rate / (12 * 100)
months = tenure_years * 12

emi = (loan_amount * monthly_rate * (1 + monthly_rate) ** months) / \
      ((1 + monthly_rate) ** months - 1)

# ----------------------------
# Scenario 1: No Prepayment
# ----------------------------
total_paid_no_prepay = emi * months
total_interest_no_prepay = total_paid_no_prepay - loan_amount

# ----------------------------
# Scenario 2: With Prepayment
# ----------------------------
remaining_principal = loan_amount - prepayment_amount

emi_after_prepay = (remaining_principal * monthly_rate * (1 + monthly_rate) ** months) / \
                    ((1 + monthly_rate) ** months - 1)

total_paid_with_prepay = (emi * 12) + (emi_after_prepay * (months - 12))
total_interest_with_prepay = total_paid_with_prepay - loan_amount

# ----------------------------
# Results
# ----------------------------
results = pd.DataFrame({
    "Scenario": ["No Prepayment", "With Prepayment"],
    "Total Interest Paid": [
        round(total_interest_no_prepay, 2),
        round(total_interest_with_prepay, 2)
    ]
})

results["Interest Saved"] = results["Total Interest Paid"].max() - results["Total Interest Paid"]

print(results)

# Save prepayment results for Power BI
results.to_csv("data/prepayment_impact.csv", index=False)

print("✅ Prepayment impact data saved for Power BI")
