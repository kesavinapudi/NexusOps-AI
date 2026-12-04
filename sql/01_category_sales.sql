SELECT
    cat_id AS category,
    SUM(total_units) AS units_sold
FROM sales_summary
GROUP BY cat_id
ORDER BY units_sold DESC;