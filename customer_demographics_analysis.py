import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "customer_demographics.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)

# Age-group distribution
age_counts = df["Age_Group"].value_counts().reindex(
    ["18-25", "26-35", "36-45", "46-55", "56+"]
).fillna(0)
plt.figure(figsize=(8, 5))
plt.bar(age_counts.index, age_counts.values)
plt.title("Customer Distribution by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "age_group_distribution.png", dpi=150)
plt.close()

# Gender distribution
gender_counts = df["Gender"].value_counts()
plt.figure(figsize=(7, 5))
plt.bar(gender_counts.index, gender_counts.values)
plt.title("Customer Distribution by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "gender_distribution.png", dpi=150)
plt.close()

# City distribution
city_counts = df["City"].value_counts()
plt.figure(figsize=(9, 5))
plt.bar(city_counts.index, city_counts.values)
plt.title("Customers by City")
plt.xlabel("City")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "city_distribution.png", dpi=150)
plt.close()

# Average income by age group
income_by_age = df.groupby("Age_Group")["Monthly_Income_INR"].mean().reindex(
    ["18-25", "26-35", "36-45", "46-55", "56+"]
)
plt.figure(figsize=(8, 5))
plt.bar(income_by_age.index, income_by_age.values)
plt.title("Average Monthly Income by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Average Monthly Income (INR)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "income_by_age_group.png", dpi=150)
plt.close()

summary = pd.DataFrame({
    "Metric": [
        "Total Customers",
        "Most Common Age Group",
        "Most Common Gender",
        "Most Common City",
        "Average Monthly Income",
        "High Spending Customers"
    ],
    "Value": [
        len(df),
        df["Age_Group"].mode()[0],
        df["Gender"].mode()[0],
        df["City"].mode()[0],
        f"₹{df['Monthly_Income_INR'].mean():,.0f}",
        int((df["Spending_Level"] == "High").sum())
    ]
})
summary.to_csv(OUTPUT_DIR / "summary_metrics.csv", index=False)

print("CUSTOMER DEMOGRAPHICS STUDY")
print("=" * 32)
print(summary.to_string(index=False))
print("\nAnalysis complete. Charts and summary saved in outputs/.")
