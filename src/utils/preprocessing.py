"""
preprocessing.py
Helper functions for loading and preparing home automation datasets.
"""
import pandas as pd
import os

def load_latest_csv(data_dir="../data"):
    """Load the most recent generated CSV file."""
    files = [f for f in os.listdir(data_dir) if f.endswith(".csv")]
    if not files:
        raise FileNotFoundError("No CSV files found in data directory.")
    files.sort()
    latest_file = files[-1]
    path = os.path.join(data_dir, latest_file)
    print(f"📂 Loading: {path}")
    return pd.read_csv(path)

def clean_dataframe(df):
    """Basic cleaning: drop NAs, enforce dtypes."""
    df = df.dropna()
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df = df.dropna(subset=["timestamp"])
    return df.reset_index(drop=True)