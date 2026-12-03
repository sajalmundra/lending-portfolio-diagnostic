import os
import csv
from pathlib import Path
import psycopg2

RAW_DIR = Path(__file__).resolve().parent.parent/"data"/"raw"
TABLES = [
    "application_train", "previous_application", "bureau", "bureau_balance",
    "POS_CASH_balance", "credit_card_balance", "installments_payments"
]

def load_table(conn,name):
    path = RAW_DIR/f"{name}.csv"
    with open(path,newline="",encoding ="utf-8") as f:
        header = next(csv.reader(f))

    cols = ", ".join(f"{col.strip().lower()} text" for col in header)

    with conn.cursor() as cur:
        cur.execute(f"DROP TABLE IF EXISTS raw.{name.lower()}")
        cur.execute(f"CREATE TABLE raw.{name.lower()} ({cols})")

        with open(path,encoding ="utf-8") as f:
            cur.copy_expert(f"COPY raw.{name.lower()} FROM STDIN WITH (FORMAT csv,HEADER true)",f)

        cur.execute(f"SELECT COUNT(*) FROM raw.{name.lower()}")
        print(name,cur.fetchone()[0])

    conn.commit()

if __name__ == "__main__":
    conn = psycopg2.connect(
        host ="localhost", dbname = "homecredit",
        user = "postgres", password =os.environ["PGPASSWORD"]
    )

    for t in TABLES:
        load_table(conn,t)

    conn.close()
    



