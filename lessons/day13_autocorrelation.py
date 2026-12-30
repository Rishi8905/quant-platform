"""
DAY 13: Autocorrelation and stationarity
Checks whether prices and returns depend on the previous day,
and whether returns behave the same in both halves of the data.
"""
import pandas as pd
from quantlib.data import get_prices, get_returns

TICKERS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]


def lag1_autocorr(series):
    """Input: a pandas Series. Output: its lag-1 autocorrelation."""
    deviation = series - series.mean()                  # value minus average
    top = (deviation * deviation.shift(1)).sum()        # today x yesterday
    bottom = (deviation ** 2).sum()                     # sum of squares
    return top / bottom


# Check: your hand example should give -0.821
print("Check:", round(lag1_autocorr(pd.Series([2, -2, 3, -3, 1, -1])), 3))

# Download prices, then turn them into daily returns
prices = get_prices(TICKERS, "2025-01-01", "2026-12-01")
returns = get_returns(prices)

half = len(returns) // 2                                # middle row number

for ticker in returns.columns:                          # one stock at a time
    first = returns[ticker].iloc[:half]                 # first half
    second = returns[ticker].iloc[half:]                # second half

    print("\n" + ticker)
    print(f"  r1 of prices : {lag1_autocorr(prices[ticker].dropna()):.3f}")
    print(f"  r1 of returns: {lag1_autocorr(returns[ticker]):.3f}")
    print(f"  mean % (1st, 2nd): {first.mean()*100:.3f}, {second.mean()*100:.3f}")
    print(f"  std  % (1st, 2nd): {first.std()*100:.3f}, {second.std()*100:.3f}")