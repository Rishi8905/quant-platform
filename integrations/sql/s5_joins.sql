-- ============================================================================
-- Topic: S5 - JOINs (INNER JOIN, LEFT JOIN across quant_platform tables)
-- ============================================================================

USE quant_platform;

-- 1) INNER JOIN: show closing price and daily return side by side for TCS.NS
SELECT
    p.date,
    p.ticker,
    p.close,
    r.daily_return
FROM prices AS p
INNER JOIN returns AS r
    ON p.date = r.date
   AND p.ticker = r.ticker
WHERE p.ticker = 'TCS.NS'
ORDER BY p.date
LIMIT 5;

-- 2) LEFT JOIN: keep ALL prices rows (Day 1 shows NULL for daily_return)
SELECT
    p.date,
    p.ticker,
    p.close,
    r.daily_return
FROM prices AS p
LEFT JOIN returns AS r
    ON p.date = r.date
   AND p.ticker = r.ticker
WHERE p.ticker = 'TCS.NS'
ORDER BY p.date
LIMIT 5;

-- 3) Anti-join: find all prices rows missing a daily return
SELECT
    p.date,
    p.ticker,
    p.close
FROM prices AS p
LEFT JOIN returns AS r
    ON p.date = r.date
   AND p.ticker = r.ticker
WHERE r.daily_return IS NULL
ORDER BY p.date, p.ticker;