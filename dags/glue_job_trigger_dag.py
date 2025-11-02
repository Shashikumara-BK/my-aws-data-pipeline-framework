"""
Airflow DAG to trigger AWS Glue job.
"""
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import boto3

def trigger_glue_job():
    client = boto3.client("glue")
    client.start_job_run(JobName="glue-etl-job")

dag = DAG("glue_job_trigger", start_date=datetime(2023,1,1), schedule="@daily", catchup=False)
PythonOperator(task_id="trigger_glue", python_callable=trigger_glue_job, dag=dag)
