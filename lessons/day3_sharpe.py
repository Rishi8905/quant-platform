# ==========================================================
# DAY 3: Functions, dictionaries and the Sharpe ratio
# Topic: def / return, dictionaries, building a results table
# ==========================================================

import yfinance as yf
import pandas as pd


def get_returns(ticker, period="6mo"):
    """Download prices for one ticker and return its daily returns.

    Inputs:  ticker (str), period (str, default "6mo")
    Output:  a series of daily returns, one per trading day
    """
    data = yf.download(ticker, period=period, progress=False)
    close = data["Close"].squeeze()
    returns = close.pct_change().dropna()
    # "return" sends the result back to the code that called the function.
    # Without it, the function gives back None (nothing).
    return returns


def summarize(returns):
    """Compute summary statistics from a series of daily returns.

    Input:   returns (daily return series)
    Output:  a dictionary with average return, annual volatility, Sharpe ratio
    """
    avg = returns.mean()
    vol = returns.std()
    # A dictionary stores key: value pairs; look up a value by its key.
    return {
        "average_return": avg,
        "annual_vol": vol * 252 ** 0.5,
        # Sharpe ratio = return per unit of risk, annualized.
        # (Risk-free rate is ignored here to keep it simple.)
        "sharpe": (avg / vol) * 252 ** 0.5,
    }


tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

# Start with an empty dictionary and add one entry per stock.
results = {}
for ticker in tickers:
    # A function inside a function: get_returns' output feeds into summarize.
    results[ticker] = summarize(get_returns(ticker))

# Turn the dictionary into a table; .T (transpose) swaps rows and columns
# so each stock gets its own row.
table = pd.DataFrame(results).T

# Sort by Sharpe ratio (highest first) and round to 4 decimals.
print(table.sort_values("sharpe", ascending=False).round(4))