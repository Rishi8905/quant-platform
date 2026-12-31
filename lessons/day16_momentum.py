"""
DAY 16: Momentum backtest
Hold a stock if its price is higher than it was n days ago.
"""
import pandas as pd
from quantlib.data import get_prices, get_returns

TICKERS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]


def total(returns):
    """Input: daily returns as decimals. Output: compounded total return."""
    return (1 + returns).prod() - 1


def momentum_position(prices, n):
    """Input: prices and lookback n. Output: 1 (hold) or 0 (cash) per day."""
    momentum = prices.pct_change(n)          # change over the last n days
    signal = (momentum > 0).astype(int)      # 1 if the price has risen
    return signal.shift(1).fillna(0)         # acted on the next day


# Check: the corrected Excel example should give 5.88 %
demo = pd.Series([50, 52, 51, 55, 58, 54])
demo_position = momentum_position(demo, 2)
print(f"Check: {total(demo_position * demo.pct_change()) * 100:.2f} %")

prices = get_prices(TICKERS, "2025-01-01", "2026-12-01")
returns = get_returns(prices)
position = momentum_position(prices, 20)

table = pd.DataFrame({
    "strategy_%": total(position * returns) * 100,
    "buy_hold_%": total(returns) * 100,
    "trades": position.diff().abs().sum(),   # number of buys and sells
})
print(table.round(2))