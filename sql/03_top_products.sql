SELECT
    item_id,
    cat_id,
    SUM(total_units) AS units_sold,
    RANK() OVER (
        ORDER BY SUM(total_units) DESC
    ) AS sales_rank
FROM sales_summary
GROUP BY item_id, cat_id
ORDER BY units_sold DESC
LIMIT 10;