import yfinance as yf
import pandas as pd

tickers = ["HDFCBANK.NS", "ICICIBANK.NS", "RELIANCE.NS", "TCS.NS", "INFY.NS"]

prices = yf.download(tickers, period="1y", progress=False)["Close"]
returns = prices.pct_change().dropna()

corr = returns.corr()
print(corr.round(2))