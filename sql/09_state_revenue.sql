WITH state_revenue AS (
    SELECT
        SUBSTR(s.store_id, 1, 2) AS state,
        SUM(s.units_sold) AS total_units,
        SUM(s.units_sold * p.sell_price)
            AS revenue
    FROM weekly_sales s
    JOIN sell_prices p
        ON s.item_id = p.item_id
        AND s.store_id = p.store_id
        AND s.wm_yr_wk = p.wm_yr_wk
    GROUP BY SUBSTR(s.store_id, 1, 2)
)
SELECT
    state,
    total_units,
    ROUND(revenue, 2) AS total_revenue,
    ROUND(
        revenue * 100.0 / SUM(revenue) OVER(),
        2
    ) AS revenue_percentage
FROM state_revenue
ORDER BY total_revenue DESC;