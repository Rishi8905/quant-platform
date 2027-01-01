-- ============================================================================
-- Topic: S3 - Schema Design (Canonical Tables for quant-platform)
-- Tables: returns, portfolio_daily_returns, metrics_summary
-- Note: prices already exists (created in S0). No backtest tables yet.
-- ============================================================================

-- Switch to the project database
USE quant_platform;

-- 1) Daily returns table (long format: 1 row per ticker per trading day)
CREATE TABLE IF NOT EXISTS returns (
    date DATE NOT NULL,                      -- Trading date (matches prices.date)
    ticker VARCHAR(20) NOT NULL,             -- Stock symbol (matches prices.ticker)
    daily_return DOUBLE NOT NULL,            -- Decimal daily return (e.g., 0.012 = +1.2%)
    PRIMARY KEY (date, ticker),              -- Composite PK: prevents duplicate rows
    FOREIGN KEY (date, ticker)               -- FK links each return to a real price row
        REFERENCES prices (date, ticker)
);

-- 2) Portfolio daily returns table (long format: 1 row per portfolio per day)
CREATE TABLE IF NOT EXISTS portfolio_daily_returns (
    date DATE NOT NULL,                      -- Trading date (ISO format YYYY-MM-DD)
    portfolio_name VARCHAR(50) NOT NULL,     -- e.g., 'All 5 equal', 'ICICI + TCS', 'TCS + INFY'
    daily_return DOUBLE NOT NULL,            -- Decimal daily portfolio return
    PRIMARY KEY (date, portfolio_name)       -- Composite PK: prevents duplicate rows
);