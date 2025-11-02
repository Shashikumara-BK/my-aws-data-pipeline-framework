"""
Airflow DAG for local ETL pipeline.
"""
from airflow import DAG
from airflow.operators.python import PythonOperator
# from airflow.operators.python_operator import PythonOperator

from datetime import datetime

from extract.extract_csv_local import extract_from_local
from transform.transform_data import clean_data
from load.load_to_rds_redshift import load_to_db

def run_etl():
    df = extract_from_local("/opt/airflow/data/customer_data.csv")
    df = clean_data(df)
    load_to_db(df, db_type="rds")

dag = DAG("etl_pipeline_local", start_date=datetime(2023,1,1), schedule="@daily", catchup=False)

PythonOperator(task_id="run_etl", python_callable=run_etl, dag=dag)
