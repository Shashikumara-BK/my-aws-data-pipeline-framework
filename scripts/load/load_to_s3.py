import boto3, os

def load_file_to_s3(local_path, bucket, key):
    s3 = boto3.client('s3')
    s3.upload_file(local_path, bucket, key)
    return f's3://{bucket}/{key}'
