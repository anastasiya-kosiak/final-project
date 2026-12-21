import sys
from pathlib import Path
import pandas as pd

DATA_FILE_PATH = Path("data/penguins.csv")

MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]

CATEGORY_COLUMNS = ["species", "island", "sex"]


def load_penguins_data(csv_path=DATA_FILE_PATH):
    if not csv_path.exists():
        print(f"The file {csv_path} is not found.")
        sys.exit(1) 
    return pd.read_csv(csv_path)


def remove_penguins_with_no_measurements(df):
    return df.dropna(subset=MEASUREMENT_COLUMNS)


def fill_missing_sex(df):
    return df.assign(sex=df["sex"].fillna("unknown"))


def print_header(title):
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


def explore_data(df):
    print_header("Exploring the data")

    rows, columns = df.shape
    print(f"Shape: {rows} rows, {columns} columns")

    print("\nColumn types:")
    print(df.dtypes)

    print("\nFirst 5 rows:")
    print(df.head().to_string())

    print("\nMissing values per column:")
    print(df.isna().sum())

    print("\nUnique values in category columns:")
    for column in CATEGORY_COLUMNS:
        values = df[column].dropna().unique()
        print(f"  {column}: {list(values)}")
    
