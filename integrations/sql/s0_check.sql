-- Use the project's database.
USE quant_platform;

-- COUNT(*) counts all rows. AS gives the result column a readable name.
SELECT COUNT(*) AS total_rows FROM prices;

-- Count rows per stock, with the first and last date of each.
SELECT ticker,                        -- the stock
       COUNT(*)  AS trading_days,     -- number of rows for that stock
       MIN(date) AS first_date,       -- earliest date
       MAX(date) AS last_date         -- latest date
FROM prices                           -- the table to read
GROUP BY ticker;                      -- make one summary row per stock