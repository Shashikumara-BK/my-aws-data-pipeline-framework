from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import boto3, os

DEFAULT_ARGS = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

def copy_s3_to_redshift(**context):
    # This is a template showing how to use the Redshift COPY command via psycopg2
    import psycopg2
    bucket = os.environ.get('S3_BUCKET', 'your-bucket-name')
    key = 'data/processed/processed_sample.csv'
    s3_path = f"s3://{bucket}/{key}"
    conn_info = {
        "host": os.environ.get('REDSHIFT_HOST', 'redshift-cluster.abcdef.us-east-1.redshift.amazonaws.com'),
        "port": os.environ.get('REDSHIFT_PORT', '5439'),
        "dbname": os.environ.get('REDSHIFT_DB', 'dev'),
        "user": os.environ.get('REDSHIFT_USER', 'awsuser'),
        "password": os.environ.get('REDSHIFT_PASSWORD', 'password')
    }
    copy_sql = f"""
    COPY staging_table
    FROM '{s3_path}'
    IAM_ROLE '{os.environ.get('REDSHIFT_IAM_ROLE', 'arn:aws:iam::123456789012:role/RedshiftCopyRole')}'
    FORMAT AS CSV
    IGNOREHEADER 1;
    """
    conn = psycopg2.connect(**conn_info)
    cur = conn.cursor()
    cur.execute(copy_sql)
    conn.commit()
    cur.close()
    conn.close()

with DAG(
    dag_id='s3_to_redshift_dag',
    default_args=DEFAULT_ARGS,
    description='Load processed CSV from S3 into Redshift using COPY',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False
) as dag:

    copy_task = PythonOperator(
        task_id='copy_s3_to_redshift',
        python_callable=copy_s3_to_redshift,
    )
