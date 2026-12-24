import numpy as np
import pandas as pd
from pathlib import Path
from adaptive_ml.data.loader import load_dataset

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "electricity.csv"

df = load_dataset(DATA_PATH)

print("\n------ DATASET OVERVIEW ------")

print("\nFirst 5 observations:")
print(df.head())

print("\nLast 5 observations:")
print(df.tail())

print("\nShape of dataset:")
print(df.shape)

print("\nColumn name:")
print(df.columns.tolist())

print("\nData types")
print(df.dtypes)

print("\nDataset information:")
print(df.info())

print("\nDescription of Dataset:")
print(df.describe())

print("\n========== MISSING VALUE ANALYSIS ==========")

print("\nMissing Values Per Column:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

print("\nMissing Value Percentage:")
print((df.isnull().sum() / len(df)) * 100)

print("\nTotal Missing Value Percentage:")
print((df.isnull().sum().sum() / df.size) * 100)


print("\n========== DUPLICATE ANALYSIS ==========")

# Total exact duplicate rows
total_duplicates = df.duplicated().sum()

print("\nTotal Duplicate Rows:")
print(total_duplicates)

# Duplicate percentage
duplicate_percentage = (total_duplicates / len(df)) * 100

print("\nDuplicate Percentage:")
print(duplicate_percentage)

# Display duplicate observations
print("\nDuplicate Observations:")
print(df[df.duplicated(keep=False)].head(10))

# Feature-only duplicate analysis
feature_duplicates = df.drop(columns=["class"]).duplicated().sum()

print("\nFeature-only Duplicates:")
print(feature_duplicates)

