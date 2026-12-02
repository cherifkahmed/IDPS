from pathlib import Path
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "filled"
OUTPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "cleaned"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

for file in sorted(INPUT_DIR.glob("*.csv")):
    print(f"\nProcessing: {file.name}")

    df = pd.read_csv(file, low_memory=False)
    df.columns = df.columns.str.strip()

    numeric = df.select_dtypes(include="number").columns

    infinite_before = np.isinf(df[numeric]).sum().sum()

    df[numeric] = df[numeric].replace([np.inf, -np.inf], np.nan)

    for column in numeric:
        if df[column].isna().any():
            median = df[column].median()
            df[column] = df[column].fillna(median)

    infinite_after = np.isinf(df[numeric]).sum().sum()
    missing_after = df[numeric].isna().sum().sum()

    output_file = OUTPUT_DIR / file.name
    df.to_csv(output_file, index=False)

    print("Infinite values replaced:", infinite_before)
    print("Infinite values remaining:", infinite_after)
    print("Missing numeric values remaining:", missing_after)
    print("Saved to:", output_file)
