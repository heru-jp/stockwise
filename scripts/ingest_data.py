import pandas as pd
from pathlib import Path
from google.cloud import bigquery


PROJECT_ID = "stockwise-517308"
DATASET_ID = "stockwise_raw"
LOCATION = "asia-northeast1"

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = (
    BASE_DIR / "data/raw/vn2-inventory-competition/Data"
)

client = bigquery.Client(
    project=PROJECT_ID,
    location=LOCATION
)


def upload_to_bigquery(df, table_name, schema):

    table_id = f"{PROJECT_ID}.{DATASET_ID}.{table_name}"

    job_config = bigquery.LoadJobConfig(
        write_disposition="WRITE_TRUNCATE",
        schema=schema
    )

    job = client.load_table_from_dataframe(
        df,
        table_id,
        job_config=job_config
    )

    job.result()

    table = client.get_table(table_id)

    print(f"{table_name}: {table.num_rows} rows uploaded")

def prepare_sales():

    sales = pd.read_csv(
        DATA_DIR / "Week 0 - 2024-04-08 - Sales.csv"
    )

    sales_long = pd.melt(
        sales,
        id_vars=["Store", "Product"],
        var_name="Date",
        value_name="Sales"
    )

    sales_long["Date"] = pd.to_datetime(
        sales_long["Date"]
    ).dt.date

    return sales_long

def prepare_stock():

    stock = pd.read_csv(
        DATA_DIR / "Week 0 - In Stock.csv"
    )

    stock_long = pd.melt(
        stock,
        id_vars=["Store", "Product"],
        var_name="Date",
        value_name="Stock"
    )

    stock_long["Date"] = pd.to_datetime(
        stock_long["Date"]
    ).dt.date

    return stock_long

def prepare_master():

    master = pd.read_csv(
        DATA_DIR / "Week 0 - Master.csv"
    )

    return master

'''Defining schemas'''

SALES_SCHEMA = [
    bigquery.SchemaField("Store", "INTEGER"),
    bigquery.SchemaField("Product", "INTEGER"),
    bigquery.SchemaField("Date", "DATE"),
    bigquery.SchemaField("Sales", "FLOAT")
]

STOCK_SCHEMA = [
    bigquery.SchemaField("Store", "INTEGER"),
    bigquery.SchemaField("Product", "INTEGER"),
    bigquery.SchemaField("Date", "DATE"),
    bigquery.SchemaField("Stock", "BOOLEAN")
]

MASTER_SCHEMA = [
    bigquery.SchemaField(column, "INTEGER")
    for column in [
        "Store", "Product", "ProductGroup",
        "Division", "Department", "DepartmentGroup",
        "StoreFormat", "Format"
    ]
]

def main():

    print("Starting data ingestion...")

    sales = prepare_sales()
    stock = prepare_stock()
    master = prepare_master()

    upload_to_bigquery(sales, "sales", SALES_SCHEMA)
    upload_to_bigquery(stock, "stock", STOCK_SCHEMA)
    upload_to_bigquery(master, "master", MASTER_SCHEMA)

    print("Data ingestion completed successfully.")

if __name__ == "__main__":
    main()
