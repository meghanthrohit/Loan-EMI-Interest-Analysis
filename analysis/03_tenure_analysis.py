import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/loan_scenarios.csv")

filtered_df = df[df["LoanAmount"] == 1000000]

filtered_df = filtered_df.sort_values("TenureYears")

print(filtered_df)

avg_df = (
    filtered_df
    .groupby("TenureYears")["EMI"]
    .mean()
    .reset_index()
)

plt.figure(figsize=(8, 5))
plt.plot(
    avg_df["TenureYears"],
    avg_df["EMI"],
    marker="o"
)

plt.title("Average EMI vs Loan Tenure")
plt.xlabel("Loan Tenure (Years)")
plt.ylabel("Average Monthly EMI")
plt.grid(True)
plt.show()
