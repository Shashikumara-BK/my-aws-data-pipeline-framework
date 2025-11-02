import boto3, os
from pathlib import Path

def extract_from_s3(bucket, key, local_path):
    s3 = boto3.client('s3')
    Path(local_path).parent.mkdir(parents=True, exist_ok=True)
    s3.download_file(bucket, key, local_path)
    return local_path

if __name__ == '__main__':
    bucket = os.environ.get('S3_BUCKET', 'your-bucket-name')
    key = 'data/raw/sample.csv'
    print(extract_from_s3(bucket, key, '/tmp/sample.csv'))
