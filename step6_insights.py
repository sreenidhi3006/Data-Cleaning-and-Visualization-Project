# ==========================================
# STEP 6 - GENERATE INSIGHTS
# ==========================================

import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

print("=" * 60)
print("PROJECT INSIGHTS")
print("=" * 60)

# Dataset Information
print(f"\nTotal Records: {len(df)}")
print(f"Total Columns: {len(df.columns)}")

# Sales Insights
if "Sales" in df.columns:
    print("\n----- SALES INSIGHTS -----")
    print(f"Average Sales : {df['Sales'].mean():.2f}")
    print(f"Maximum Sales : {df['Sales'].max():.2f}")
    print(f"Minimum Sales : {df['Sales'].min():.2f}")

# Profit Insights
if "Profit" in df.columns:
    print("\n----- PROFIT INSIGHTS -----")
    print(f"Average Profit : {df['Profit'].mean():.2f}")
    print(f"Maximum Profit : {df['Profit'].max():.2f}")
    print(f"Minimum Profit : {df['Profit'].min():.2f}")

# Category Insights
if "Category" in df.columns:
    print("\n----- CATEGORY INSIGHTS -----")
    print(df["Category"].value_counts())

# Region Insights
if "Region" in df.columns:
    print("\n----- REGION INSIGHTS -----")
    print(df["Region"].value_counts())

# Correlation
if "Sales" in df.columns and "Profit" in df.columns:
    corr = df["Sales"].corr(df["Profit"])
    print("\n----- CORRELATION -----")
    print(f"Sales and Profit Correlation: {corr:.3f}")

print("\n" + "=" * 60)
print("STEP 6 COMPLETED SUCCESSFULLY!")
print("=" * 60)
