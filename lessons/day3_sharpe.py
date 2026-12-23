import yfinance as yf
import pandas as pd

def get_returns(ticker, period="6mo"):
    data = yf.download(ticker, period=period, progress=False)
    close = data["Close"].squeeze()
    returns = close.pct_change().dropna()
    return returns

def summarize(returns):
    avg = returns.mean()
    vol = returns.std()
    return {
        "average_return": avg,
        "annual_vol": vol * 252 **0.5,
        "sharpe": (avg / vol) * 252 **0.5,
    }

tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

results = {}
for ticker in tickers:
    results[ticker] = summarize(get_returns(ticker))

table = pd.DataFrame(results).T
print(table.sort_values("sharpe", ascending=False).round(4))