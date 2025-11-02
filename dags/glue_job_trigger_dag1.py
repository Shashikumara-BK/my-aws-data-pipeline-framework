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

def trigger_glue_job(**context):
    client = boto3.client('glue')
    job_name = os.environ.get('GLUE_JOB_NAME', 'example-glue-job')
    response = client.start_job_run(JobName=job_name)
    return response.get('JobRunId')

with DAG(
    dag_id='glue_job_trigger_dag',
    default_args=DEFAULT_ARGS,
    description='Trigger AWS Glue job from Airflow',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False
) as dag:

    trigger = PythonOperator(
        task_id='trigger_glue_job',
        python_callable=trigger_glue_job,
    )
