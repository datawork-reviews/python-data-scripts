#!/usr/bin/env python3
"""
csv_cleaner.py — clean and normalize a CSV file
Usage: python csv_cleaner.py input.csv output.csv
"""

import sys
import pandas as pd


def clean_csv(input_path: str, output_path: str) -> None:
    df = pd.read_csv(input_path)
    print(f"Loaded {len(df)} rows, {len(df.columns)} columns")

    before = len(df)
    df = df.drop_duplicates()
    print(f"Removed {before - len(df)} duplicate rows")

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    df.columns = (
        df.columns.str.strip().str.lower()
        .str.replace(" ", "_")
        .str.replace(r"[^a-z0-9_]", "", regex=True)
    )

    df = df.dropna(axis=1, how="all")
    df.to_csv(output_path, index=False)
    print(f"Saved: {output_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python csv_cleaner.py input.csv output.csv")
        sys.exit(1)
    clean_csv(sys.argv[1], sys.argv[2])
