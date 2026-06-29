# ==========================================
# STEP 3 - DATA CLEANING
# ==========================================

import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("dataset.csv")

print("=" * 60)
print("DATA CLEANING PROCESS")
print("=" * 60)

# ------------------------------------------
# 1. Missing Values
# ------------------------------------------

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Fill missing numeric values with the column mean
numeric_columns = df.select_dtypes(include=np.number).columns
df[numeric_columns] = df[numeric_columns].fillna(df[numeric_columns].mean())

# Fill missing text values with 'Unknown'
text_columns = df.select_dtypes(include='object').columns
df[text_columns] = df[text_columns].fillna("Unknown")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# ------------------------------------------
# 2. Remove Duplicate Rows
# ------------------------------------------

duplicates_before = df.duplicated().sum()
print(f"\nDuplicate Rows Before: {duplicates_before}")

df = df.drop_duplicates()

duplicates_after = df.duplicated().sum()
print(f"Duplicate Rows After : {duplicates_after}")

# ------------------------------------------
# 3. Detect Outliers (IQR Method)
# ------------------------------------------

print("\nChecking Outliers...")

for column in numeric_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = ((df[column] < lower) | (df[column] > upper)).sum()

    print(f"{column} : {outliers} outliers")

# ------------------------------------------
# 4. Save Cleaned Dataset
# ------------------------------------------

df.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned dataset saved as 'cleaned_dataset.csv'")

print("\nFinal Dataset Shape:", df.shape)

print("\nSTEP 3 COMPLETED SUCCESSFULLY!")
