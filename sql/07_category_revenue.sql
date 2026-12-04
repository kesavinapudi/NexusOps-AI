SELECT
    m.cat_id AS category,
    SUM(s.units_sold) AS total_units,
    ROUND(SUM(s.units_sold * p.sell_price), 2)
        AS total_revenue
FROM weekly_sales s
JOIN sell_prices p
    ON s.item_id = p.item_id
    AND s.store_id = p.store_id
    AND s.wm_yr_wk = p.wm_yr_wk
JOIN (
    SELECT DISTINCT item_id, cat_id
    FROM sales_summary
) m ON s.item_id = m.item_id
WHERE s.units_sold > 0
GROUP BY m.cat_id
ORDER BY total_revenue DESC;