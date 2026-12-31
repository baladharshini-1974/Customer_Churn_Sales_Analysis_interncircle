
import pandas as pd
from pathlib import Path

from src.recommendations import generate_recommendations

ROOT = Path(__file__).resolve().parent

DATA_PATH = ROOT / "output" / "cleaned_data.csv"

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("\nCUSTOMER CHURN AND SALES ANALYSIS")
print("=" * 45)

# Dataset information
print("\nDataset Shape:", df.shape)

print("\nTotal Revenue:")
print(df["Revenue"].sum())

# Generate recommendations
print("\nBUSINESS RECOMMENDATIONS")
print("=" * 45)

recommendations = generate_recommendations(df)

for recommendation in recommendations:
    print("-", recommendation)

print("\nProject execution completed!")
