from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_DIR = PROJECT_ROOT / "dataset" / "processed" / "deduplicated"

for file in sorted(DATASET_DIR.glob("*.csv")):
    print(f"\n{'=' * 60}")
    print(file.name)

    df = pd.read_csv(file, low_memory=False)
    df.columns = df.columns.str.strip()

    missing = df.isna().sum()
    missing = missing[missing > 0]

    if missing.empty:
        print("No missing values.")
    else:
        print(missing.to_string())
