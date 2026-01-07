import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# Load the loan scenarios data
# ----------------------------
df = pd.read_csv("data/loan_scenarios.csv")

# ----------------------------
# Filter one loan scenario for clarity
# Example: Loan = 10,00,000 and Tenure = 20 years
# ----------------------------
filtered_df = df[
    (df["LoanAmount"] == 1000000) &
    (df["TenureYears"] == 20)
]

# ----------------------------
# Sort by interest rate
# ----------------------------
filtered_df = filtered_df.sort_values("InterestRate")

# ----------------------------
# Plot: Interest Rate vs EMI
# ----------------------------
plt.figure(figsize=(8, 5))
plt.plot(
    filtered_df["InterestRate"],
    filtered_df["EMI"],
    marker="o"
)

plt.title("Impact of Interest Rate on EMI")
plt.xlabel("Interest Rate (%)")
plt.ylabel("Monthly EMI")
plt.grid(True)

plt.tight_layout()
plt.show()
