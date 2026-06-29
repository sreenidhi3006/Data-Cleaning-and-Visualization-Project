# ==========================================
# STEP 5 - DATA VISUALIZATION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

# Create charts folder if it doesn't exist
os.makedirs("charts", exist_ok=True)

# Set plot style
sns.set_style("whitegrid")

# -------------------------------
# 1. Histogram (Sales)
# -------------------------------
if "Sales" in df.columns:
    plt.figure(figsize=(8,5))
    sns.histplot(df["Sales"], bins=30, kde=True)
    plt.title("Sales Distribution")
    plt.xlabel("Sales")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("charts/sales_histogram.png")
    plt.close()

# -------------------------------
# 2. Box Plot (Profit)
# -------------------------------
if "Profit" in df.columns:
    plt.figure(figsize=(8,5))
    sns.boxplot(x=df["Profit"])
    plt.title("Profit Box Plot")
    plt.tight_layout()
    plt.savefig("charts/profit_boxplot.png")
    plt.close()

# -------------------------------
# 3. Scatter Plot (Sales vs Profit)
# -------------------------------
if "Sales" in df.columns and "Profit" in df.columns:
    plt.figure(figsize=(8,5))
    sns.scatterplot(data=df, x="Sales", y="Profit")
    plt.title("Sales vs Profit")
    plt.tight_layout()
    plt.savefig("charts/sales_profit_scatter.png")
    plt.close()

# -------------------------------
# 4. Correlation Heatmap
# -------------------------------
numeric_df = df.select_dtypes(include="number")

if len(numeric_df.columns) > 1:
    plt.figure(figsize=(10,6))
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("charts/correlation_heatmap.png")
    plt.close()

# -------------------------------
# 5. Category Count Plot
# -------------------------------
if "Category" in df.columns:
    plt.figure(figsize=(8,5))
    sns.countplot(data=df, x="Category")
    plt.title("Products by Category")
    plt.tight_layout()
    plt.savefig("charts/category_count.png")
    plt.close()

# -------------------------------
# 6. Region Count Plot
# -------------------------------
if "Region" in df.columns:
    plt.figure(figsize=(8,5))
    sns.countplot(data=df, x="Region")
    plt.title("Orders by Region")
    plt.tight_layout()
    plt.savefig("charts/region_count.png")
    plt.close()

print("=" * 50)
print("All charts generated successfully!")
print("Charts are saved in the 'charts' folder.")
print("=" * 50)
