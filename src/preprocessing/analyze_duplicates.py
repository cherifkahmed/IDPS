from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT / "dataset" / "processed" / "grouped" / "cicids2017_grouped.csv"
)

df = pd.read_csv(INPUT_FILE, low_memory=False)

df.columns = df.columns.str.strip()

# Count duplicated complete rows
duplicate_mask = df.duplicated(keep="first")

duplicate_count = duplicate_mask.sum()

print("=" * 50)
print("DUPLICATE ANALYSIS")
print("=" * 50)

print("Total records:", len(df))
print("Unique records:", len(df) - duplicate_count)
print("Duplicate records:", duplicate_count)

print("Duplicate percentage:", round(duplicate_count / len(df) * 100, 4), "%")

# Show duplicate counts by label
print("\nDuplicates by class:")

duplicates_by_class = df.loc[duplicate_mask, "Label"].value_counts()

print(duplicates_by_class.to_string())

# Save duplicate rows for inspection
duplicates = df.loc[duplicate_mask]

output_file = PROJECT_ROOT / "dataset" / "processed" / "duplicate_records.csv"

duplicates.to_csv(output_file, index=False)

print("\nDuplicate records saved to:", output_file)
