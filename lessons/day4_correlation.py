# ==========================================================
# DAY 4: Correlation
# Topic: downloading many stocks at once, vectorization, .corr()
# ==========================================================

import yfinance as yf
import pandas as pd

tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

# Passing the whole list downloads all stocks in ONE call.
# ["Close"] keeps only the closing prices: one column per stock.
prices = yf.download(tickers, period="1y", progress=False)["Close"]

# pct_change() on the whole table computes returns for every column at once.
# This is VECTORIZATION: one operation on all the data, no loop needed.
returns = prices.pct_change().dropna()

# Correlation: how closely two stocks move together.
#   +1 = move identically, 0 = unrelated, -1 = move oppositely.
# Low correlation between holdings = better diversification.
corr = returns.corr()

# The diagonal is always 1.0 (a stock is perfectly correlated with itself).
print(corr.round(2))