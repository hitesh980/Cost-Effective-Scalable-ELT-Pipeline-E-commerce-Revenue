-- category_revenue_summary.sql

SELECT
    product_category,
    ROUND(SUM(CAST(total_price AS DOUBLE)), 2) AS total_revenue,
    COUNT(transaction_id) AS transaction_count
-- Direct read from your generated raw CSV file!
FROM '/Users/hiteshallakki/Documents/my_cost_pipeline/data/raw' 
GROUP BY 1
ORDER BY total_revenue DESC
