import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/loan_scenarios.csv")

# Calculate total months
df["TotalMonths"] = df["TenureYears"] * 12

# Total amount paid over loan life
df["TotalPaid"] = df["EMI"] * df["TotalMonths"]

# Total interest paid
df["TotalInterest"] = df["TotalPaid"] - df["LoanAmount"]

# Group by tenure
interest_by_tenure = df.groupby("TenureYears")["TotalInterest"].mean()

# Plot
plt.figure()
plt.plot(
    interest_by_tenure.index,
    interest_by_tenure.values,
    marker='o'
)

plt.title("Total Interest Paid vs Loan Tenure")
plt.xlabel("Loan Tenure (Years)")
plt.ylabel("Total Interest Paid")
plt.grid(True)

plt.show()
