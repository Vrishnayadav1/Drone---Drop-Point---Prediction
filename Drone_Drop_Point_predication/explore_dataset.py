import pandas as pd

# CSV file read karna
data = pd.read_csv("drone_dataset.csv")

# First 5 rows
print("First 5 Rows:")
print(data.head())

# Last 5 rows
print("\nLast 5 Rows:")
print(data.tail())

# Total rows and columns
print("\nDataset Shape:")
print(data.shape)

# Column names
print("\nColumn Names:")
print(data.columns)

# Dataset information
print("\nDataset Information:")
data.info()

# Statistical summary
print("\nDataset Statistics:")
print(data.describe())

# Missing values check
print("\nMissing Values:")
print(data.isnull().sum())

# Duplicate rows check
print("\nDuplicate Rows:")
print(data.duplicated().sum())