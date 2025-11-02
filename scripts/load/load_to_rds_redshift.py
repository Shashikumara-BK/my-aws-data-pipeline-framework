"""
Load transformed data into AWS RDS or Redshift.
"""
import pandas as pd
from sqlalchemy import create_engine
import os

def load_to_db(df, db_type="rds", table="customers"):
    if db_type == "rds":
        conn_str = f"postgresql+psycopg2://{os.getenv('RDS_USER')}:{os.getenv('RDS_PASSWORD')}@{os.getenv('RDS_HOST')}/{os.getenv('RDS_DB')}"
    else:
        conn_str = f"postgresql+psycopg2://{os.getenv('REDSHIFT_USER')}:{os.getenv('REDSHIFT_PASSWORD')}@{os.getenv('REDSHIFT_HOST')}/{os.getenv('REDSHIFT_DB')}"
    engine = create_engine(conn_str)
    df.to_sql(table, engine, if_exists="replace", index=False)
