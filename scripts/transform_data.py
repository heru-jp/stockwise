from pathlib import Path
from google.cloud import bigquery


PROJECT_ID = "stockwise-517308"
LOCATION = "asia-northeast1"

BASE_DIR = Path(__file__).resolve().parents[1]
SQL_DIR = BASE_DIR / "sql"

client = bigquery.Client(
    project=PROJECT_ID,
    location=LOCATION
)


def run_sql(filename):

    sql = (SQL_DIR / filename).read_text()

    job = client.query(sql)
    job.result()

    print(f"{filename}: completed successfully")


def main():

    print("Starting SQL transformations...")

    run_sql("create_retail_data.sql")
    run_sql("create_features.sql")

    print("All transformations completed successfully.")


if __name__ == "__main__":
    main()
