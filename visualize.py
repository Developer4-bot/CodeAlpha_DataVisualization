import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

df = pd.DataFrame({
    "category": ["Books", "Electronics", "Clothing", "Home", "Sports", "Stationery"],
    "revenue": [42000, 98000, 54000, 39000, 31000, 18500],
    "orders": [420, 310, 610, 290, 240, 520],
    "rating": [4.6, 4.3, 4.1, 4.4, 4.2, 4.7],
})

df["avg_order_value"] = df["revenue"] / df["orders"]

Path("charts").mkdir(exist_ok=True)
sns.set_theme(style="whitegrid")

# Chart 1: Revenue by Category
plt.figure(figsize=(9, 5))
ax = sns.barplot(data=df.sort_values("revenue", ascending=False), x="revenue", y="category")
ax.set_title("Revenue by Category")
ax.set_xlabel("Revenue (INR)")
ax.set_ylabel("Category")
plt.tight_layout()
plt.savefig("charts/revenue_by_category.png", dpi=150)
plt.close()

# Chart 2: Rating vs Average Order Value
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="rating", y="avg_order_value", size="orders", sizes=(80, 400), legend="brief")
plt.title("Rating vs Average Order Value (Size = Orders)")
plt.xlabel("Average Rating")
plt.ylabel("Avg Order Value (INR)")
plt.tight_layout()
plt.savefig("charts/rating_vs_aov.png", dpi=150)
plt.close()

print(df.to_string(index=False))
print("\nCharts saved in charts/ folder.")