SELECT
    store_id,
    state_id,
    COUNT(DISTINCT item_id) AS total_products,
    SUM(total_units) AS units_sold,
    ROUND(
        SUM(total_units) * 100.0 /
        (SELECT SUM(total_units) FROM sales_summary),
        2
    ) AS sales_percentage
FROM sales_summary
GROUP BY store_id, state_id
ORDER BY units_sold DESC;