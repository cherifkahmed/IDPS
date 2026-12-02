from pathlib import Path
from collections import Counter
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_DIR = PROJECT_ROOT / "dataset" / "raw" / "MachineLearningCVE"

# Store the number of occurrences of each label
total_counts = Counter()

csv_files = sorted(DATASET_DIR.glob("*.csv"))

print(f"Found {len(csv_files)} CSV files")

for file in csv_files:
    print(f"\nProcessing: {file.name}")

    file_counts = Counter()

    # Read the dataset in chunks to save RAM
    for chunk in pd.read_csv(file, chunksize=100_000, low_memory=False):
        # Normalize column names
        chunk.columns = chunk.columns.str.strip()

        if "Label" not in chunk.columns:
            raise ValueError(f"Label column missing in {file.name}")

        # Normalize label strings
        labels = chunk["Label"].astype("string").str.strip()

        counts = labels.value_counts()

        file_counts.update(counts.to_dict())
        total_counts.update(counts.to_dict())

    print("Labels in this file:")

    for label, count in file_counts.most_common():
        print(f"{label:<30} {count:>12,}")

print("\n" + "=" * 50)
print("GLOBAL CLASS DISTRIBUTION")
print("=" * 50)

for label, count in total_counts.most_common():
    print(f"{label:<30} {count:>12,}")

print("-" * 50)
print(f"TOTAL FLOWS: {sum(total_counts.values()):,}")
print(f"TOTAL CLASSES: {len(total_counts)}")
