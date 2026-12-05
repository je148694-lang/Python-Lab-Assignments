
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for i in range(n):
    label, sales = input().split()

    records.append({
        "Label": label,
        "Sales": float(sales)
    })

df = pd.DataFrame(records)

total_sales = df["Sales"].sum()

highest_index = df["Sales"].idxmax()
highest_label = df.loc[highest_index, "Label"]

print("Total Sales:", format(total_sales, ".2f"))
print("Highest Sales Label:", highest_label)

# Matplotlib Line Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Label", y="Sales", order=df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()
