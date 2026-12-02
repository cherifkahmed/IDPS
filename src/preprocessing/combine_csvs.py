from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "cleaned"
OUTPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "combined"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

csv_files = sorted(INPUT_DIR.glob("*.csv"))

dataframes = []

for file in csv_files:
    print(f"Reading: {file.name}")

    df = pd.read_csv(file, low_memory=False)
    df.columns = df.columns.str.strip()

    dataframes.append(df)

combined_df = pd.concat(dataframes, ignore_index=True)

output_file = OUTPUT_DIR / "cicids2017_combined.csv"

combined_df.to_csv(output_file, index=False)

print("\n" + "=" * 50)
print("Combination completed!")
print("Files combined:", len(csv_files))
print("Total rows:", len(combined_df))
print("Total columns:", len(combined_df.columns))
print("Saved to:", output_file)
