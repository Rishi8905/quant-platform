-- Topic: S1 SELECT basics (SELECT, WHERE, ORDER BY, LIMIT)

-- Use the project's database.
USE quant_platform;

-- Choose columns and limit the number of rows.
SELECT date, ticker FROM prices LIMIT 10;

-- Filter one stock over a date range (both ends included).
SELECT date, close FROM prices
WHERE ticker = 'HDFCBANK.NS'
  AND date BETWEEN '2026-01-01' AND '2026-01-31';

-- Brackets make OR apply before AND.
SELECT date, ticker, close FROM prices
WHERE (ticker = 'TCS.NS' OR ticker = 'INFY.NS')
  AND date = '2025-01-01';

-- IN is the shorter form for a list of values.
SELECT date, ticker, close FROM prices
WHERE ticker IN ('TCS.NS', 'INFY.NS')
  AND date = '2025-01-01';

-- Sort by two columns, separated by a comma.
SELECT date, ticker, close FROM prices
WHERE date BETWEEN '2025-01-01' AND '2025-01-03'
ORDER BY ticker ASC, date DESC;

-- Lowest closing price: sort ascending and keep one row.
SELECT date, close FROM prices
WHERE ticker = 'INFY.NS'
ORDER BY close ASC
LIMIT 1;