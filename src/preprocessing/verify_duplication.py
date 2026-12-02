from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_DIR = PROJECT_ROOT / "dataset" / "processed" / "deduplicated"
for file in sorted(DATASET_DIR.glob("*.csv")):
    print(f"\nChecking: {file.name}")

    df = pd.read_csv(file, low_memory=False)

    duplicates = df.duplicated().sum()

    print("Total rows:", len(df))
    print("Remaining duplicates:", duplicates)

    if duplicates == 0:
        print("Status: CLEAN")
    else:
        print("Status: DUPLICATES FOUND")
