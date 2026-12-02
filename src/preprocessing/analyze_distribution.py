from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_FILE = (
    PROJECT_ROOT / "dataset" / "processed" / "combined" / "cicids2017_combined.csv"
)

df = pd.read_csv(DATASET_FILE, low_memory=False)

df.columns = df.columns.str.strip()

label_counts = df["Label"].value_counts()

distribution = pd.DataFrame(
    {"Count": label_counts, "Percentage": (label_counts / len(df) * 100).round(3)}
)

print(distribution.to_string())

print("\nTotal records:", len(df))
print("Number of classes:", df["Label"].nunique())
