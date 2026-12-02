from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT / "dataset" / "processed" / "combined" / "cicids2017_combined.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "dataset" / "processed" / "grouped"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "cicids2017_grouped.csv"

# Load dataset
df = pd.read_csv(INPUT_FILE, low_memory=False)

# Normalize column names and labels
df.columns = df.columns.str.strip()
df["Label"] = df["Label"].astype(str).str.strip()


def group_label(label):

    if label == "BENIGN":
        return "BENIGN"

    if label in [
        "DDoS",
        "DoS Hulk",
        "DoS GoldenEye",
        "DoS slowloris",
        "DoS Slowhttptest",
    ]:
        return "DOS_DDOS"

    if label == "PortScan":
        return "PORTSCAN"

    if label.startswith("Web Attack"):
        return "WEB_ATTACK"

    if label in ["FTP-Patator", "SSH-Patator"]:
        return "BRUTE_FORCE"

    if label in ["Bot", "Infiltration", "Heartbleed"]:
        return "UNKNOWN_ATTACK"

    return None


# Apply label grouping
df["Label"] = df["Label"].apply(group_label)

# Check for labels that were not mapped
unmapped = df["Label"].isna().sum()

print("Unmapped records:", unmapped)

if unmapped > 0:
    raise ValueError("Some labels were not mapped. Check the original labels.")

# Display grouped distribution
print("\nGrouped label distribution:")

distribution = pd.DataFrame(
    {
        "Count": df["Label"].value_counts(),
        "Percentage": (df["Label"].value_counts(normalize=True) * 100).round(3),
    }
)

print(distribution.to_string())

# Save grouped dataset
df.to_csv(OUTPUT_FILE, index=False)

print("\nGrouping completed!")
print("Total records:", len(df))
print("Number of classes:", df["Label"].nunique())
print("Saved to:", OUTPUT_FILE)
