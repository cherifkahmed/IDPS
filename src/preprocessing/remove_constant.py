from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT_ROOT / "dataset" / "processed" / "final" / "cicids2017_final.csv"

OUTPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "features"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "cicids2017_features.csv"

df = pd.read_csv(INPUT_FILE, low_memory=False)

original_columns = len(df.columns)

# Identify constant columns, excluding the target label
constant_columns = [
    column
    for column in df.columns
    if column != "Label" and df[column].nunique(dropna=False) <= 1
]

# Remove constant columns
df = df.drop(columns=constant_columns)

df.to_csv(OUTPUT_FILE, index=False)

print("Constant columns removed:")
for column in constant_columns:
    print("-", column)

print("\nOriginal columns:", original_columns)
print("Remaining columns:", len(df.columns))
print("Remaining features:", len(df.columns) - 1)
print("Total records:", len(df))
print("\nSaved to:", OUTPUT_FILE)
