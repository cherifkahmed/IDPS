from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT / "dataset" / "processed" / "grouped" / "cicids2017_grouped.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "final"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "cicids2017_final.csv"

# Load grouped dataset
df = pd.read_csv(INPUT_FILE, low_memory=False)

original_count = len(df)

# Remove exact duplicate rows
df = df.drop_duplicates(keep="first")

removed_count = original_count - len(df)

# Save final dataset
df.to_csv(OUTPUT_FILE, index=False)

print("=" * 50)
print("CROSS-FILE DUPLICATE REMOVAL")
print("=" * 50)

print("Original records:", original_count)
print("Remaining records:", len(df))
print("Duplicates removed:", removed_count)

print("\nFinal class distribution:")
print(df["Label"].value_counts().to_string())

print("\nSaved to:", OUTPUT_FILE)
