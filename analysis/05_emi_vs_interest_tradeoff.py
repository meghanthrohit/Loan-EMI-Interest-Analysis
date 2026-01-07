import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/loan_scenarios.csv")

# Create trade-off plot
plt.figure(figsize=(8, 5))

plt.scatter(
    df["EMI"],
    df["TotalInterest"],
    alpha=0.7
)

plt.title("EMI vs Total Interest Paid (Trade-off Analysis)")
plt.xlabel("Monthly EMI")
plt.ylabel("Total Interest Paid")
plt.grid(True)

plt.tight_layout()
plt.show()
