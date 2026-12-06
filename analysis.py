
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Step 1: Load CSV file
folder = Path(__file__).parent
data = pd.read_csv(folder / "sales_data.csv")

# Step 2: Display data
print("SALES DATA")
print(data)

# Step 3: Check missing values
print("\nMISSING VALUES")
print(data.isnull().sum())

# Step 4: Calculate average and total
print("\nSALES ANALYSIS")
print("Total Revenue:", data["Revenue"].sum())
print("Average Revenue:", data["Revenue"].mean())
print("Total Units Sold:", data["Units_Sold"].sum())

# Step 5: Find highest revenue product
best_product = data.loc[
    data["Revenue"].idxmax(), "Product"
]
print("Highest Revenue Product:", best_product)

# Step 6: Statistical summary
print("\nSTATISTICAL SUMMARY")
print(data.describe())

# Create output folder
output = folder / "output"
output.mkdir(exist_ok=True)

# Step 7: Bar Chart
plt.figure(figsize=(8, 5))
plt.bar(data["Product"], data["Revenue"])
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(output / "bar_chart.png")
plt.show()

# Step 8: Scatter Plot
plt.figure(figsize=(8, 5))
plt.scatter(data["Units_Sold"], data["Revenue"])
plt.title("Units Sold vs Revenue")
plt.xlabel("Units Sold")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig(output / "scatter_plot.png")
plt.show()

# Step 9: Heatmap
plt.figure(figsize=(7, 5))
sns.heatmap(
    data[["Units_Sold", "Unit_Price", "Revenue"]].corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Sales Correlation Heatmap")
plt.tight_layout()
plt.savefig(output / "heatmap.png")
plt.show()

print("\nProject completed successfully!")
