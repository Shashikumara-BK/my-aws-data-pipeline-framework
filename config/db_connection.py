"""
Database connection helper for RDS and Redshift
"""
import psycopg2
import os


def get_connection(db_type="rds"):
    if db_type == "rds":
        return psycopg2.connect(host=os.getenv("RDS_HOST"), user=os.getenv("RDS_USER"), password=os.getenv("RDS_PASSWORD"))
    else:
        return psycopg2.connect(host=os.getenv("REDSHIFT_HOST"), user=os.getenv("REDSHIFT_USER"), password=os.getenv("REDSHIFT_PASSWORD"))
