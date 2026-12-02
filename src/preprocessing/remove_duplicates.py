from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_DIR = PROJECT_ROOT / "dataset" / "raw" / "MachineLearningCVE"
OUTPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "deduplicated"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

for file in sorted(INPUT_DIR.glob("*.csv")):
    print(f"\nProcessing: {file.name}")

    df = pd.read_csv(file, low_memory=False)
    df.columns = df.columns.str.strip()

    original_rows = len(df)

    df = df.drop_duplicates(keep="first")

    removed_rows = original_rows - len(df)

    output_file = OUTPUT_DIR / file.name
    df.to_csv(output_file, index=False)

    print("Original rows:", original_rows)
    print("Remaining rows:", len(df))
    print("Removed duplicates:", removed_rows)
