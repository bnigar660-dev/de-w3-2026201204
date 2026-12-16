-- 5c: filial uzre ayliq gelir artimi faizi (LAG)
WITH monthly AS (
    SELECT b.branch_name,
           d.year,
           d.month,
           SUM(f.quantity * i.price) AS revenue
    FROM fact_loan AS f
    JOIN dim_date   AS d ON d.date_key   = f.date_key
    JOIN dim_branch AS b ON b.branch_key = f.branch_key
    JOIN dim_item   AS i ON i.item_key   = f.item_key
    GROUP BY b.branch_name, d.year, d.month
),
with_prev AS (
    SELECT branch_name, year, month, revenue,
           LAG(revenue) OVER (
               PARTITION BY branch_name
               ORDER BY year, month
           ) AS prev_revenue
    FROM monthly
)
SELECT branch_name, year, month,
       ROUND(revenue, 2)      AS revenue,
       ROUND(prev_revenue, 2) AS prev_revenue,
       ROUND(100.0 * (revenue - prev_revenue) / NULLIF(prev_revenue, 0), 2) AS growth_pct
FROM with_prev
ORDER BY branch_name, year, month;