CREATE OR REPLACE TABLE
    `stockwise-517308.stockwise_analytics.features` AS

SELECT
    *,

    LAG(Demand, 1) OVER base_window AS demand_lag_1,
    LAG(Demand, 2) OVER base_window AS demand_lag_2,
    LAG(Demand, 4) OVER base_window AS demand_lag_4,

    AVG(Demand) OVER window_4 AS demand_rolling_mean_4,
    AVG(Demand) OVER window_8 AS demand_rolling_mean_8,

    STDDEV(Demand) OVER window_4 AS demand_rolling_std_4

FROM `stockwise-517308.stockwise_analytics.retail_data`

WINDOW
    base_window AS (
        PARTITION BY Store, Product
        ORDER BY Date
    ),

    window_4 AS (
        base_window
        ROWS BETWEEN 4 PRECEDING AND 1 PRECEDING
    ),

    window_8 AS (
        base_window
        ROWS BETWEEN 8 PRECEDING AND 1 PRECEDING
    );
