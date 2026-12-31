"""
DAY 15: Moving-average crossover backtest
Hold a stock when its short average is above its long average.
"""
import pandas as pd
from quantlib.data import get_prices, get_returns

TICKERS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]


def total(returns):
    """Input: daily returns as decimals. Output: compounded total return."""
    return (1 + returns).prod() - 1


def crossover_position(prices, short, long):
    """Input: prices and two window sizes. Output: 1 (hold) or 0 (cash) per day."""
    fast = prices.rolling(short).mean()      # short moving average
    slow = prices.rolling(long).mean()       # long moving average
    signal = (fast > slow).astype(int)       # decided after the close
    return signal.shift(1).fillna(0)         # acted on the next day


# Check: your Excel example should give -12.50 %
demo = pd.Series([20, 22, 24, 23, 21, 20])
demo_position = crossover_position(demo, 2, 3)
print(f"Check: {total(demo_position * demo.pct_change()) * 100:.2f} %")

prices = get_prices(TICKERS, "2025-01-01", "2026-12-01")
returns = get_returns(prices)
position = crossover_position(prices, 20, 50)

table = pd.DataFrame({
    "strategy_%": total(position * returns) * 100,
    "buy_hold_%": total(returns) * 100,
    "trades": position.diff().abs().sum(),   # each buy or sell counts as 1
})
print(table.round(2))