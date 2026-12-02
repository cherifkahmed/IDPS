from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATASET_DIR = PROJECT_ROOT / "dataset" / "raw" / "MachineLearningCVE"

for file in sorted(DATASET_DIR.glob("*.csv")):
    print(f"\n{'=' * 60}")
    print(file.name)

    df = pd.read_csv(file, low_memory=False)

    df.columns = df.columns.str.strip()

    numeric = df.select_dtypes(include="number")

    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:", df.isna().sum().sum())
    print("Infinite values:", np.isinf(numeric).sum().sum())
    print("Duplicate rows:", df.duplicated().sum())
