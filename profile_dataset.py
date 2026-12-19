"""Summarize completeness of the historical public dataset without changing it."""
import argparse
from pathlib import Path
import pandas as pd

DEFAULT_DATA = Path(__file__).resolve().parent / "ArmsTrack.csv"
REQUIRED = {"ID", "Country_of_Origin", "Category", "Year_Introduced"}

def profile(path):
    data = pd.read_csv(path, low_memory=False)
    missing = REQUIRED.difference(data.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    years = pd.to_numeric(data["Year_Introduced"], errors="coerce")
    print(f"Rows: {len(data):,}")
    print(f"Duplicate IDs: {data['ID'].duplicated().sum()}")
    print(f"Introduction year coverage: {years.min()}–{years.max()}")
    print("\nMissing data (%)")
    print(data.isna().mean().mul(100).sort_values(ascending=False).round(2).to_string())

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATA)
    profile(parser.parse_args().dataset)
