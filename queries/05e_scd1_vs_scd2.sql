-- 5e: oxucu filialina gore gelir: SCD 2 (tarixi versiya) vs SCD 1 (cari filial)
WITH scd2 AS (
    SELECT p.branch,
           SUM(f.quantity * i.price) AS revenue
    FROM fact_loan AS f
    JOIN dim_person AS p ON p.person_key = f.person_key
    JOIN dim_item   AS i ON i.item_key   = f.item_key
    GROUP BY p.branch
),
scd1 AS (
    SELECT c.branch,
           SUM(f.quantity * i.price) AS revenue
    FROM fact_loan AS f
    JOIN dim_person AS v ON v.person_key = f.person_key
    JOIN dim_person AS c ON c.person_id = v.person_id AND c.is_current
    JOIN dim_item   AS i ON i.item_key   = f.item_key
    GROUP BY c.branch
)
SELECT COALESCE(a.branch, b.branch)      AS branch,
       ROUND(a.revenue, 2)               AS scd2_revenue,
       ROUND(b.revenue, 2)               AS scd1_revenue,
       ROUND(a.revenue - b.revenue, 2)   AS diff,
       ROUND(100.0 * (a.revenue - b.revenue) / b.revenue, 2) AS diff_pct
FROM scd2 AS a
FULL JOIN scd1 AS b ON a.branch = b.branch
ORDER BY branch;