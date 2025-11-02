from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import boto3
import os

DEFAULT_ARGS = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

def extract_from_s3(**context):
    s3 = boto3.client('s3')
    bucket = os.environ.get('S3_BUCKET', 'your-bucket-name')
    key = 'data/raw/sample.csv'
    local_path = '/tmp/sample.csv'
    s3.download_file(bucket, key, local_path)
    return local_path

def transform(**context):
    import pandas as pd
    local_path = context['ti'].xcom_pull(task_ids='extract_task')
    df = pd.read_csv(local_path)
    # Simple transform example
    df['processed_at'] = datetime.utcnow()
    out_path = '/tmp/processed_sample.csv'
    df.to_csv(out_path, index=False)
    return out_path

def load_to_s3(**context):
    s3 = boto3.client('s3')
    bucket = os.environ.get('S3_OUTPUT_BUCKET', 'your-output-bucket')
    out_path = context['ti'].xcom_pull(task_ids='transform_task')
    s3.upload_file(out_path, bucket, 'data/processed/processed_sample.csv')

with DAG(
    dag_id='etl_pipeline_dag',
    default_args=DEFAULT_ARGS,
    description='Simple ETL: S3 -> transform -> S3',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    max_active_runs=1,
) as dag:

    extract_task = PythonOperator(
        task_id='extract_task',
        python_callable=extract_from_s3,
        provide_context=True,
    )

    transform_task = PythonOperator(
        task_id='transform_task',
        python_callable=transform,
        provide_context=True,
    )

    load_task = PythonOperator(
        task_id='load_task',
        python_callable=load_to_s3,
        provide_context=True,
    )

    extract_task >> transform_task >> load_task
