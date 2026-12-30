"""
DAY 14: Signals and look-ahead bias
Rule: if today's return is positive, hold the stock tomorrow.
Compares honest, cheating and buy-and-hold total returns.
"""
import pandas as pd
from quantlib.data import get_prices, get_returns

TICKERS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]


def total(returns):
    """Input: daily returns as decimals. Output: compounded total return."""
    return (1 + returns).prod() - 1                 # multiply all, remove start


def make_signal(returns):
    """Input: daily returns. Output: 1 on up days, 0 otherwise."""
    return (returns > 0).astype(int)


# Check: your hand example should give 0.92 %
demo = pd.Series([0.01, 0.02, -0.03, 0.01, 0.02])
demo_position = make_signal(demo).shift(1).fillna(0)   # yesterday's signal
print(f"Check: {total(demo_position * demo) * 100:.2f} %")

returns = get_returns(get_prices(TICKERS, "2025-01-01", "2026-12-01"))

signal = make_signal(returns)                       # decided after each close
position = signal.shift(1).fillna(0)                # used on the NEXT day

honest = total(position * returns)                  # one number per stock
cheat = total(signal * returns)                     # look-ahead: wrong on purpose
hold = total(returns)                               # always invested

table = pd.DataFrame({"honest": honest, "cheat": cheat, "buy_hold": hold})
print((table * 100).round(2))                       # show as percentages