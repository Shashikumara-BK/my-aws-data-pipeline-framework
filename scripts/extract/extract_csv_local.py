"""
Extract data from a local CSV file.
"""
import pandas as pd

def extract_from_local(csv_path):
    df = pd.read_csv(csv_path)
    return df
