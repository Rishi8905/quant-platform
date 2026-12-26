"""Topic: S0, load daily closing prices from quantlib into MySQL."""

# text() marks a string as an SQL command.
from sqlalchemy import text

# The connection function you just tested.
from integrations.sql.db import get_engine
# Your core package: we import it and never edit it.
from quantlib.data import get_prices

# The same five stocks as main.py.
TICKERS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]
START = "2025-01-01"  # first date wanted
END = "2026-12-01"    # not included, so data stops at 30 Nov 2026

# "Upsert": insert a new row, or update it if (date, ticker) already exists.
# :date, :ticker and :close are blanks that Python fills in for each row.
UPSERT = text("""
    INSERT INTO prices (date, ticker, close)
    VALUES (:date, :ticker, :close) AS new_row
    ON DUPLICATE KEY UPDATE close = new_row.close
""")


def to_long(prices):
    """Turn a wide table (a column per stock) into a long one (a row per stock per day)."""
    # Name the date index "date", then turn it into a normal column.
    table = prices.rename_axis("date").reset_index()
    # melt stacks the stock columns into two columns: ticker and close.
    long = table.melt(id_vars="date", var_name="ticker", value_name="close")
    # Remove the time of day, keeping only the date.
    long["date"] = long["date"].dt.date
    # Give the reshaped table back.
    return long


def main():
    """Download prices, reshape them and save them in MySQL."""
    # Download with your function, then reshape.
    long = to_long(get_prices(TICKERS, START, END))
    # Stop with a clear message if nothing was downloaded.
    if long.empty:
        raise SystemExit("No prices downloaded. Check your internet and retry.")
    # Turn each table row into a dictionary that fills the blanks above.
    rows = long.to_dict(orient="records")
    # begin() saves all rows together, or none if something fails.
    with get_engine().begin() as connection:
        # Run the upsert once for every row.
        connection.execute(UPSERT, rows)
    # Report how many rows were sent.
    print(f"Loaded {len(rows)} rows into prices.")


# Run main() only when this file is run directly.
if __name__ == "__main__":
    main()