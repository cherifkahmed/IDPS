from pathlib import Path
import pandas as pd

# Location of the original dataset
DATASET_DIR = Path("dataset/raw/MachineLearningCVE")

# Find all CSV files
csv_files = list(DATASET_DIR.glob("*.csv"))

print(f"Found {len(csv_files)} CSV files")

for file in csv_files:
    print("\n" + "=" * 70)
    print(f"FILE: {file.name}")
    print("=" * 70)

    # Read only five rows for initial inspection
    df = pd.read_csv(file, nrows=5, low_memory=False)

    print("\nColumns:")
    for column in df.columns:
        print(repr(column))

    print("\nFirst five rows:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)
