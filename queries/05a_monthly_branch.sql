-- 5a: filial uzre ayliq goturme sayi ve gelir (gelir = quantity * price)
WITH monthly AS (
    SELECT b.branch_name,
           d.year,
           d.month,
           COUNT(*)                   AS loan_count,
           SUM(f.quantity * i.price)  AS revenue
    FROM fact_loan AS f
    JOIN dim_date   AS d ON d.date_key   = f.date_key
    JOIN dim_branch AS b ON b.branch_key = f.branch_key
    JOIN dim_item   AS i ON i.item_key   = f.item_key
    GROUP BY b.branch_name, d.year, d.month
)
SELECT branch_name, year, month, loan_count, ROUND(revenue, 2) AS revenue
FROM monthly
ORDER BY branch_name, year, month;