from pathlib import Path
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATASET_DIR = PROJECT_ROOT / "dataset" / "processed" / "filled"

for file in sorted(DATASET_DIR.glob("*.csv")):
    df = pd.read_csv(file, low_memory=False)
    df.columns = df.columns.str.strip()

    numeric = df.select_dtypes(include="number")
    infinite = np.isinf(numeric).sum()
    infinite = infinite[infinite > 0]

    print(f"\n{'=' * 60}")
    print(file.name)

    if infinite.empty:
        print("No infinite values.")
    else:
        print(infinite.to_string())
