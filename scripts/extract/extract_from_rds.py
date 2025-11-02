import psycopg2, os

def extract_from_rds(query):
    conn = psycopg2.connect(
        host=os.environ.get('RDS_HOST'),
        dbname=os.environ.get('RDS_DB'),
        user=os.environ.get('RDS_USER'),
        password=os.environ.get('RDS_PASSWORD'),
        port=os.environ.get('RDS_PORT', 5432)
    )
    cur = conn.cursor()
    cur.execute(query)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows
