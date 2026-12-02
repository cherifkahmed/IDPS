from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT / "dataset" / "processed" / "features" / "cicids2017_features.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "split"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(INPUT_FILE, low_memory=False)

# Separate features and target
X = df.drop(columns=["Label"])
y = df["Label"]

# Validate feature data
if X.isna().any().any():
    raise ValueError("Missing values found in features.")

if np.isinf(X.select_dtypes(include="number")).any().any():
    raise ValueError("Infinite values found in features.")

print("Features:", X.shape)
print("Labels:", y.shape)
print("Classes:", y.nunique())

# Split: 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# Save training and testing datasets
train_df = X_train.copy()
train_df["Label"] = y_train

test_df = X_test.copy()
test_df["Label"] = y_test

train_df.to_csv(OUTPUT_DIR / "train.csv", index=False)
test_df.to_csv(OUTPUT_DIR / "test.csv", index=False)

print("\nSplit completed!")
print("Training records:", len(train_df))
print("Testing records:", len(test_df))

print("\nTraining distribution:")
print(y_train.value_counts())

print("\nTesting distribution:")
print(y_test.value_counts())
