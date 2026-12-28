-- Topic: S2 aggregates, GROUP BY and HAVING (plus the MIN query)

-- One row per stock for 2025.
SELECT ticker, COUNT(*) AS trading_days, ROUND(AVG(close), 2) AS average
FROM prices
WHERE date BETWEEN '2025-01-01' AND '2025-12-31'
GROUP BY ticker
ORDER BY average DESC;

-- Stocks whose highest close in 2025 was above 1500.
SELECT ticker, ROUND(MAX(close), 2) AS maximum
FROM prices
WHERE date BETWEEN '2025-01-01' AND '2025-12-31'
GROUP BY ticker
HAVING MAX(close) > 1500;

-- The inner query makes 5 rows; the outer WHERE then filters them.
SELECT * FROM (
    SELECT ticker, MAX(close) AS maximum
    FROM prices
    GROUP BY ticker
) AS summary
WHERE maximum > 1500;