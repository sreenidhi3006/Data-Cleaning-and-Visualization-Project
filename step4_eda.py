# ==========================================
# STEP 4 - EXPLORATORY DATA ANALYSIS (EDA)
# ==========================================

import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

print("=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe(include="all"))

# Numeric Columns
print("\nNumeric Columns:")
print(df.select_dtypes(include="number").columns.tolist())

# Categorical Columns
print("\nCategorical Columns:")
print(df.select_dtypes(include="object").columns.tolist())

# -----------------------------
# Mean, Median and Mode
# -----------------------------
print("\nMean:")
print(df.mean(numeric_only=True))

print("\nMedian:")
print(df.median(numeric_only=True))

print("\nMode:")
print(df.mode().iloc[0])

# -----------------------------
# Correlation Matrix
# -----------------------------
print("\nCorrelation Matrix:")
print(df.corr(numeric_only=True))

# -----------------------------
# Top 5 Highest Sales (if column exists)
# -----------------------------
if "Sales" in df.columns:
    print("\nTop 5 Highest Sales:")
    print(df.nlargest(5, "Sales"))

# -----------------------------
# Top 5 Highest Profit (if column exists)
# -----------------------------
if "Profit" in df.columns:
    print("\nTop 5 Highest Profit:")
    print(df.nlargest(5, "Profit"))

# -----------------------------
# Value Counts for Category Columns
# -----------------------------
for col in df.select_dtypes(include="object").columns:
    print(f"\nValue Counts for {col}:")
    print(df[col].value_counts().head(10))

print("\nSTEP 4 COMPLETED SUCCESSFULLY!")
