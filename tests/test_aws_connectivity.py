import boto3

def test_s3_list_buckets():
    s3 = boto3.client('s3')
    # This test will pass only if AWS credentials are configured in the environment
    buckets = s3.list_buckets()
    assert 'Buckets' in buckets
