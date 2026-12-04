SELECT
    SUM(s.units_sold) AS total_units,
    ROUND(
        SUM(s.units_sold * p.sell_price), 2
    ) AS total_revenue
FROM weekly_sales s
INNER JOIN sell_prices p
    ON s.item_id = p.item_id
    AND s.store_id = p.store_id
    AND s.wm_yr_wk = p.wm_yr_wk;