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


print("\n------ SCHEMA VALIDATION ------")

print("\nUnique values in day:")
print(sorted(df["day"].unique()))

print("\nUnique values in class:")
print(df["class"].unique())

print("\nData Types:")
print(df.dtypes)


print("\n------ INFINITE VALUE ANALYSIS")

numeric_df = df.select_dtypes(include="number")

infinite_values = np.isinf(numeric_df).sum()

print("\nInfinite values per feature:")
print(infinite_values)

print("\nTotal infinite values:")
print(infinite_values.sum())


print("\n ------RANGE VALIDATION------")

numeric_df = df.select_dtypes(include="number")

print("\nMinimum Values:")
print(numeric_df.min())

print("\nMaximum values:")
print(numeric_df.max())

print("\nValues below 0:")
print((numeric_df < 0).sum())

print("\nValues above 1:")
print((numeric_df > 1).sum())



print("\n========== NORMALIZED FEATURE VALIDATION ==========")

normalized_features = [
    "date",
    "period",
    "nswprice",
    "nswdemand",
    "vicprice",
    "vicdemand",
    "transfer"
]

normalized_df = df[normalized_features]

print("\nValues below 0:")
print((normalized_df < 0).sum())

print("\nValues above 1:")
print((normalized_df > 1).sum())



print("\n========== CONSTANT FEATURE ANALYSIS ==========")

for column in df.columns:

    unique_count = df[column].nunique()

    print(f"{column}: {unique_count} unique values")

    if unique_count == 1:
        print(f"WARNING: {column} is a constant feature")


print("\n========== TARGET VARIABLE ANALYSIS ==========")

print("\nClass counts:")
print(df["class"].value_counts())

print("\nClass percentages:")
print(df["class"].value_counts(normalize=True) * 100)

print("\nTotal observations:")
print(len(df))



print("\n========== CLASS DISTRIBUTION BY DAY ==========")

day_class_counts = pd.crosstab(
    df["day"],
    df["class"]
)

print("\nClass counts by day:")
print(day_class_counts)

print("\nClass percentages by day:")
print(
    pd.crosstab(
        df["day"],
        df["class"],
        normalize="index"
    ) * 100
)



print("\n========== CLASS DISTRIBUTION OVER TIME ==========")

date_labels = [f"Period {i}" for i in range(1, 11)]

date_periods = pd.cut(
    df["date"],
    bins=10,
    labels=date_labels,
    include_lowest=True
)

print("\nClass counts by chronological period:")

print(
    pd.crosstab(
        date_periods,
        df["class"]
    )
)

print("\nClass percentages by chronological period:")

print(
    pd.crosstab(
        date_periods,
        df["class"],
        normalize="index"
    ) * 100
)


print("\n========== DATE DISTRIBUTION INVESTIGATION ==========")

print("\nUnique date values:")
print(df["date"].nunique())

print("\nDate value frequencies:")
print(df["date"].value_counts().sort_index())

print("\nDate descriptive statistics:")
print(df["date"].describe())

print("\nDate quantiles:")
print(df["date"].quantile(
    [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1]
))


print("\n========== DATE FREQUENCY VALIDATION ==========")

date_counts = df["date"].value_counts()

print("\nObservations per date:")
print(date_counts.value_counts().sort_index())

print("\nMinimum observations per date:")
print(date_counts.min())

print("\nMaximum observations per date:")
print(date_counts.max())

print("\nTotal date groups:")
print(len(date_counts))


print("\n========== CHRONOLOGICAL ORDER VALIDATION ==========")

print("\nIs date monotonically increasing?")
print(df["date"].is_monotonic_increasing)

print("\nNumber of date decreases:")
print((df["date"].diff() < 0).sum())



print("\n========== CHRONOLOGICAL BREAK INVESTIGATION ==========")

date_diff = df["date"].diff()

break_indices = df.index[date_diff < 0]

print("\nBreak indices:")
print(break_indices.tolist())

for index in break_indices:

    print(f"\nBreak at index: {index}")

    print(
        df.loc[
            index - 2:index + 2,
            ["date", "day", "period", "class"]
        ]
    )



print("\n========== REPEATED DATE GROUP INVESTIGATION ==========")

repeated_dates = date_counts[date_counts > 48]

print("\nDates with more than 48 observations:")
print(repeated_dates)

for date_value in repeated_dates.index:

    print(f"\nDate value: {date_value}")

    selected = df[df["date"] == date_value]

    print("Day values:")
    print(selected["day"].value_counts().sort_index())

    print("Period values:")
    print(selected["period"].value_counts().sort_index())



print("\n========== FIFTH BREAK DETAILED INSPECTION ==========")

print(
    df.loc[
        40695:40715,
        ["date", "day", "period", "class"]
    ].to_string()
)



print("\n========== DAILY SEQUENCE IDENTIFICATION ==========")

daily_groups = (
    df.groupby(["date", "day"], observed=True)
    .size()
)

print("\nTotal unique (date, day) combinations:")
print(len(daily_groups))

print("\nObservations per (date, day) combination:")
print(daily_groups.value_counts().sort_index())

print("\nCombinations with unexpected observation counts:")
print(daily_groups[daily_groups != 48])



print("\n========== DAILY PERIOD VALIDATION ==========")

period_counts = (
    df.groupby(["date", "day"], observed=True)["period"]
    .nunique()
)

print("\nUnique period counts per daily group:")
print(period_counts.value_counts().sort_index())

print("\nGroups that do not contain 48 unique periods:")
print(period_counts[period_counts != 48])


print("\n========== PERIOD SEQUENCE INTEGRITY ==========")

expected_periods = sorted(df["period"].unique())

invalid_groups = []

for (date_value, day_value), group in df.groupby(
    ["date", "day"],
    observed=True
):

    actual_periods = sorted(group["period"].unique())

    if actual_periods != expected_periods:
        invalid_groups.append((date_value, day_value))

print("\nExpected unique period values:")
print(len(expected_periods))

print("\nDaily groups with incorrect period sequences:")
print(len(invalid_groups))

print("\nInvalid groups:")
print(invalid_groups)



print("\n========== DAILY GROUP ORDER ANALYSIS ==========")

daily_order = (
    df.groupby(
        ["date", "day"],
        sort=False,
        observed=True
    )
    .agg(
        first_index=("period", lambda x: x.index.min()),
        last_index=("period", lambda x: x.index.max()),
        observations=("period", "size")
    )
    .reset_index()
)

print("\nFirst 15 daily groups in original order:")
print(daily_order.head(15).to_string(index=False))

print("\nLast 15 daily groups in original order:")
print(daily_order.tail(15).to_string(index=False))

print("\nTotal daily groups:")
print(len(daily_order))


print("\n========== DAILY GROUP CONTINUITY ==========")

expected_first_indices = list(range(0, len(df), 48))

actual_first_indices = daily_order["first_index"].tolist()

print("\nExpected daily group count:")
print(len(expected_first_indices))

print("\nActual daily group count:")
print(len(actual_first_indices))

print("\nFirst indices match expected 48-row blocks:")
print(expected_first_indices == actual_first_indices)

print("\nDaily group block differences:")
print(daily_order["first_index"].diff().dropna().value_counts())