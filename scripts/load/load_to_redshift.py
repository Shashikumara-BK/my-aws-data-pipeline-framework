import psycopg2, os

def load_to_redshift(copy_sql):
    conn = psycopg2.connect(
        host=os.environ.get('REDSHIFT_HOST'),
        dbname=os.environ.get('REDSHIFT_DB'),
        user=os.environ.get('REDSHIFT_USER'),
        password=os.environ.get('REDSHIFT_PASSWORD'),
        port=os.environ.get('REDSHIFT_PORT', 5439)
    )
    cur = conn.cursor()
    cur.execute(copy_sql)
    conn.commit()
    cur.close()
    conn.close()
