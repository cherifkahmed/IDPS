from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT_ROOT / "dataset" / "processed" / "final" / "cicids2017_final.csv"

df = pd.read_csv(INPUT_FILE, low_memory=False)

print("=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

print("Shape:", df.shape)

print("\nData types:")
print(df.dtypes.value_counts())

print("\nNon-numeric columns:")
non_numeric = df.select_dtypes(exclude="number").columns.tolist()

for column in non_numeric:
    print(f"{column}: {df[column].nunique()} unique values")

print("\nConstant columns:")
constant_columns = [
    column
    for column in df.columns
    if column != "Label" and df[column].nunique(dropna=False) <= 1
]

print(constant_columns)

print("\nFirst five rows of non-numeric columns:")
print(df[non_numeric].head().to_string(index=False))

print("\nFeature inspection completed.")


constant_columns = [
    column
    for column in df.columns
    if column != "Label" and df[column].nunique(dropna=False) <= 1
]

print("\nConstant feature values:")

for column in constant_columns:
    print(f"{column}: {df[column].iloc[0]}")
