-- 5d: heç vaxt goturulmemis kitablar (anti-join: LEFT JOIN ... IS NULL)
SELECT i.item_id, i.title, i.category, i.price
FROM dim_item AS i
LEFT JOIN fact_loan AS f ON f.item_key = i.item_key
WHERE f.loan_key IS NULL
ORDER BY i.item_id;