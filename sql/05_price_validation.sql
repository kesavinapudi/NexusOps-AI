SELECT
    COUNT(*) AS total_sales_records,
    SUM(
        CASE WHEN p.sell_price IS NULL
        THEN 1 ELSE 0 END
    ) AS missing_price_records,
    SUM(
        CASE WHEN p.sell_price IS NULL
        AND s.units_sold > 0
        THEN 1 ELSE 0 END
    ) AS missing_prices_with_sales
FROM weekly_sales s
LEFT JOIN sell_prices p
    ON s.item_id = p.item_id
    AND s.store_id = p.store_id
    AND s.wm_yr_wk = p.wm_yr_wk;
