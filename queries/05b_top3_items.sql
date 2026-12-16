-- 5b: her ayin top-3 kitabi (goturulen miqdara gore); RANK ve DENSE_RANK yan-yana
WITH item_month AS (
    SELECT d.month,
           i.item_id,
           i.title,
           SUM(f.quantity) AS total_qty
    FROM fact_loan AS f
    JOIN dim_date AS d ON d.date_key = f.date_key
    JOIN dim_item AS i ON i.item_key = f.item_key
    GROUP BY d.month, i.item_id, i.title
),
ranked AS (
    SELECT month, item_id, title, total_qty,
           RANK()       OVER (PARTITION BY month ORDER BY total_qty DESC) AS rnk,
           DENSE_RANK() OVER (PARTITION BY month ORDER BY total_qty DESC) AS drnk
    FROM item_month
)
SELECT month, item_id, title, total_qty, rnk, drnk
FROM ranked
WHERE drnk <= 3
ORDER BY month, rnk, item_id;