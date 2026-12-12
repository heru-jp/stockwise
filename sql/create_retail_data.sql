CREATE OR REPLACE TABLE
    `stockwise-517308.stockwise_analytics.retail_data` AS

WITH combined_data AS (

    SELECT
        s.*,
        st.Stock,
        m.* EXCEPT(Store, Product),
        CASE
            WHEN st.Stock = TRUE THEN s.Sales
            ELSE NULL
        END AS Demand

    FROM `stockwise-517308.stockwise_raw.sales` AS s

    LEFT JOIN `stockwise-517308.stockwise_raw.stock` AS st
        ON s.Store = st.Store
        AND s.Product = st.Product
        AND s.Date = st.Date

    LEFT JOIN `stockwise-517308.stockwise_raw.master` AS m
        ON s.Store = m.Store
        AND s.Product = m.Product
)

SELECT *
FROM combined_data;
