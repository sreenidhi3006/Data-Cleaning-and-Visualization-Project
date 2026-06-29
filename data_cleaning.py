# ==========================================
# STEP 2 - UNDERSTAND THE DATASET
# ==========================================

import pandas as pd

# Load the dataset
df = pd.read_csv("dataset.csv")

# Display the first 5 rows
print("=" * 60)
print("FIRST 5 ROWS OF THE DATASET")
print("=" * 60)
print(df.head())

# Display the shape of the dataset
print("\n" + "=" * 60)
print("DATASET SHAPE")
print("=" * 60)
print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")

# Display column names
print("\n" + "=" * 60)
print("COLUMN NAMES")
print("=" * 60)
for column in df.columns:
    print(column)

# Display dataset information
print("\n" + "=" * 60)
print("DATASET INFORMATION")
print("=" * 60)
df.info()

# Display missing values
print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)
print(df.isnull().sum())

# Display duplicate rows
print("\n" + "=" * 60)
print("DUPLICATE ROWS")
print("=" * 60)
print(df.duplicated().sum())

# Display statistical summary
print("\n" + "=" * 60)
print("STATISTICAL SUMMARY")
print("=" * 60)
print(df.describe(include="all"))

print("\n" + "=" * 60)
print("STEP 2 COMPLETED SUCCESSFULLY!")
print("=" * 60)
