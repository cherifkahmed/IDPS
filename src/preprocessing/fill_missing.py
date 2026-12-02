from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "deduplicated"
OUTPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "filled"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

for file in sorted(INPUT_DIR.glob("*.csv")):
    print(f"\nProcessing: {file.name}")

    df = pd.read_csv(file, low_memory=False)
    df.columns = df.columns.str.strip()

    missing_before = df["Flow Bytes/s"].isna().sum()

    if missing_before > 0:
        most_frequent = df["Flow Bytes/s"].mode()[0]
        df["Flow Bytes/s"] = df["Flow Bytes/s"].fillna(most_frequent)

    missing_after = df["Flow Bytes/s"].isna().sum()

    output_file = OUTPUT_DIR / file.name
    df.to_csv(output_file, index=False)

    print("Missing before:", missing_before)
    print("Most frequent value:", most_frequent if missing_before else "Not needed")
    print("Missing after:", missing_after)
    print("Saved to:", output_file)
