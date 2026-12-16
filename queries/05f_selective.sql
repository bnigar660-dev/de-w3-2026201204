EXPLAIN ANALYZE
SELECT COUNT(*), SUM(quantity)
FROM fact_loan
WHERE person_key = 21;