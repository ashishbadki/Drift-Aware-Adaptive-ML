import openml
from pathlib import Path

#project root directory 
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_ID = 151

dataset = openml.datasets.get_dataset(DATASET_ID)

print("Dataset Name :", dataset.name)
print("Dataset ID :", dataset.id)
print("Dataset Version :", dataset.version)
print("Dataset Description :", dataset.description)


print("\n--- DATASET SCHEMA ---")

print("Default Target :", dataset.default_target_attribute)

X, y, categorical_indicator, attribute_name = dataset.get_data(
    dataset_format="dataframe",
    target=dataset.default_target_attribute
)

print("\nFeature name:")
print(X.columns.tolist())

print("\nTarget name:")
print(y.name)

print("\nDataset Shape:")
print(X.shape)

print("\nFeature Data type:")
print(X.dtypes)

print("\nFirst 5 Observations:")
print(X.head())

print("\nTarget Samples:")
print(y.head())


#Raw data directory 
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

#Create directory if does not exists 
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

#Combine features and target
raw_data = X.copy()
raw_data[y.name] = y

#Save dataset
output_path = RAW_DATA_DIR / "electricity.csv"

raw_data.to_csv(output_path, index=False)

print("Saved Dataset")
print("File location:", output_path)
print("Saved shape:", raw_data.shape)
print("File exists:", output_path.exists())