"""
Main orchestrator to run ETL pipeline locally or trigger via Airflow/Glue.
"""
import argparse
from extract.extract_csv_local import extract_from_local
from transform.transform_data import clean_data
from load.load_to_rds_redshift import load_to_db

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run ETL pipeline")
    parser.add_argument("--csv", default="data/customer_data.csv")
    args = parser.parse_args()

    df = extract_from_local(args.csv)
    df = clean_data(df)
    load_to_db(df, db_type="rds")
