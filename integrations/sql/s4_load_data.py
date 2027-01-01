"""Topic: S4 - Load returns, portfolio_daily_returns, and metrics_summary via upsert.

Reuses integrations/sql/db.py for the MySQL connection (password prompted at runtime).
Only imports quantlib; never modifies quantlib/.
"""

# date gives today's date for metrics_summary.run_date.
from datetime import date

# text() wraps raw SQL safely for SQLAlchemy with :named placeholders.
from sqlalchemy import text

# Reuse our project's connection helper (asks for password via getpass).
from integrations.sql.db import get_engine
# Import canonical data, portfolio, and metrics helpers from quantlib (read-only).
from quantlib.data import get_prices, get_returns
from quantlib.metrics import (
    annual_volatility,
    max_drawdown,
    sharpe_ratio,
    total_return,
)
from quantlib.portfolio import custom_weights, equal_weights, portfolio_returns

# Canonical project parameters (from hub Part-1 v7)
TICKERS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]
START = "2025-01-01"
END = "2026-12-01"  # yfinance END is exclusive -> last trading day is 2026-11-30
RISK_FREE_RATE = 0.055  # Annual rf assumption (must match hub)


def load_returns(conn, returns_wide):
    """Reshape wide daily returns to long rows and upsert into returns table."""
    # stack() turns ticker columns into rows: index becomes (date, ticker).
    long_series = returns_wide.stack()

    # Build a list of dictionaries matching the :named SQL placeholders.
    rows = [
        {
            "date": dt.date(),              # Python date object -> MySQL DATE
            "ticker": str(ticker),          # e.g., 'TCS.NS'
            "daily_return": float(value),   # plain Python float (not numpy float64)
        }
        for (dt, ticker), value in long_series.items()
    ]

    # Modern MySQL 9.x upsert using row alias "AS new" (no deprecation warning).
    upsert_sql = text(
        """
        INSERT INTO returns (date, ticker, daily_return)
        VALUES (:date, :ticker, :daily_return) AS new
        ON DUPLICATE KEY UPDATE
            daily_return = new.daily_return
        """
    )

    conn.execute(upsert_sql, rows)
    print(f"Upserted {len(rows)} rows into returns.")


def build_standard_portfolios(returns_wide):
    """Build the 3 canonical portfolio return Series from hub Part-1 v7."""
    return {
        "All 5 equal": portfolio_returns(returns_wide, equal_weights(returns_wide)),
        "ICICI + TCS": portfolio_returns(
            returns_wide, custom_weights(returns_wide, {"ICICIBANK.NS": 0.5, "TCS.NS": 0.5})
        ),
        "TCS + INFY": portfolio_returns(
            returns_wide, custom_weights(returns_wide, {"TCS.NS": 0.5, "INFY.NS": 0.5})
        ),
    }


def load_portfolio_returns(conn, portfolios):
    """Upsert daily returns for all standard portfolios (long format)."""
    rows = []
    for portfolio_name, series in portfolios.items():
        for dt, value in series.items():
            rows.append(
                {
                    "date": dt.date(),
                    "portfolio_name": portfolio_name,
                    "daily_return": float(value),
                }
            )

    upsert_sql = text(
        """
        INSERT INTO portfolio_daily_returns (date, portfolio_name, daily_return)
        VALUES (:date, :portfolio_name, :daily_return) AS new
        ON DUPLICATE KEY UPDATE
            daily_return = new.daily_return
        """
    )
    conn.execute(upsert_sql, rows)
    print(f"Upserted {len(rows)} rows into portfolio_daily_returns.")


def load_metrics_summary(conn, portfolios, run_date):
    """Compute canonical metrics per portfolio and upsert into metrics_summary."""
    rows = []
    for portfolio_name, series in portfolios.items():
        rows.append(
            {
                "run_date": run_date,
                "portfolio_name": portfolio_name,
                "total_return": float(total_return(series)),
                "annual_vol": float(annual_volatility(series)),
                "sharpe": float(sharpe_ratio(series, risk_free_rate=RISK_FREE_RATE)),
                "risk_free_rate": float(RISK_FREE_RATE),
                "max_drawdown": float(max_drawdown(series)),
            }
        )

    # Exact hub column order: run_date, portfolio_name, total_return,
    # annual_vol, sharpe, risk_free_rate, max_drawdown
    upsert_sql = text(
        """
        INSERT INTO metrics_summary (
            run_date,
            portfolio_name,
            total_return,
            annual_vol,
            sharpe,
            risk_free_rate,
            max_drawdown
        )
        VALUES (
            :run_date,
            :portfolio_name,
            :total_return,
            :annual_vol,
            :sharpe,
            :risk_free_rate,
            :max_drawdown
        ) AS new
        ON DUPLICATE KEY UPDATE
            total_return = new.total_return,
            annual_vol = new.annual_vol,
            sharpe = new.sharpe,
            risk_free_rate = new.risk_free_rate,
            max_drawdown = new.max_drawdown
        """
    )
    conn.execute(upsert_sql, rows)
    print(f"Upserted {len(rows)} rows into metrics_summary for {run_date}.")


if __name__ == "__main__":
    prices = get_prices(TICKERS, START, END)
    returns_wide = get_returns(prices)
    portfolios = build_standard_portfolios(returns_wide)
    run_date = date.today()

    engine = get_engine()
    with engine.begin() as conn:
        load_returns(conn, returns_wide)
        load_portfolio_returns(conn, portfolios)
        load_metrics_summary(conn, portfolios, run_date)