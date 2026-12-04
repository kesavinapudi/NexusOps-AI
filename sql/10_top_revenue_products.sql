SELECT
    s.item_id,
    SUM(s.units_sold) AS total_units,
    ROUND(SUM(s.units_sold * p.sell_price), 2)
        AS total_revenue,
    RANK() OVER (
        ORDER BY SUM(s.units_sold * p.sell_price) DESC
    ) AS revenue_rank
FROM weekly_sales s
JOIN sell_prices p
    ON s.item_id = p.item_id
    AND s.store_id = p.store_id
    AND s.wm_yr_wk = p.wm_yr_wk
GROUP BY s.item_id
ORDER BY revenue_rank
LIMIT 10;