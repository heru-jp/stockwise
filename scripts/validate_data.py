from google.cloud import bigquery


PROJECT_ID = "stockwise-517308"
LOCATION = "asia-northeast1"

client = bigquery.Client(
    project=PROJECT_ID,
    location=LOCATION
)


def validate_features():

    query = """
        SELECT
            COUNT(*) AS total_rows,
            COUNT(DISTINCT Store) AS total_stores,
            COUNT(DISTINCT Product) AS total_products,
            COUNTIF(Demand IS NULL) AS missing_demand,
            COUNTIF(Stock IS NULL) AS missing_stock,
            COUNTIF(ProductGroup IS NULL) AS missing_product_group
        FROM `stockwise-517308.stockwise_analytics.features`
    """

    result = list(client.query(query).result())[0]

    expected = {
        "total_rows": 94043,
        "total_stores": 67,
        "total_products": 297,
        "missing_demand": 10517,
        "missing_stock": 0,
        "missing_product_group": 0
    }

    for metric, expected_value in expected.items():

        actual_value = result[metric]

        if actual_value != expected_value:
            raise ValueError(
                f"{metric}: expected {expected_value}, "
                f"got {actual_value}"
            )

        print(f"PASS: {metric} = {actual_value}")


def main():

    print("Starting data quality checks...")

    validate_features()

    print("All data quality checks passed.")


if __name__ == "__main__":
    main()
