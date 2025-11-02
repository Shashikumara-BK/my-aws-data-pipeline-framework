import pandas as pd

def transform_pandas(input_csv, output_csv):
    df = pd.read_csv(input_csv)
    # Example cleaning
    df.dropna(inplace=True)
    df['ingested_at'] = pd.Timestamp.utcnow()
    df.to_csv(output_csv, index=False)
    return output_csv
