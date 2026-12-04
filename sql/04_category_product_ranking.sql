WITH product_sales AS (
    SELECT
        cat_id,
        item_id,
        SUM(total_units) AS units_sold
    FROM sales_summary
    GROUP BY cat_id, item_id
),
ranked_products AS (
    SELECT
        *,
        DENSE_RANK() OVER (
            PARTITION BY cat_id
            ORDER BY units_sold DESC
        ) AS category_rank
    FROM product_sales
)
SELECT *
FROM ranked_products
WHERE category_rank <= 5
ORDER BY cat_id, category_rank;