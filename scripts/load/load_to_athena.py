import boto3, os

def load_to_athena(s3_output_path, database, query):
    client = boto3.client('athena')
    resp = client.start_query_execution(
        QueryString=query,
        QueryExecutionContext={'Database': database},
        ResultConfiguration={'OutputLocation': s3_output_path}
    )
    return resp
