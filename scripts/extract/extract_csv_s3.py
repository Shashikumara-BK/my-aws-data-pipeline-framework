"""
Extract data from CSV files stored in S3.
"""
import boto3
import pandas as pd
from io import StringIO

def extract_from_s3(bucket, key):
    s3 = boto3.client("s3")
    csv_obj = s3.get_object(Bucket=bucket, Key=key)
    return pd.read_csv(StringIO(csv_obj["Body"].read().decode("utf-8")))
