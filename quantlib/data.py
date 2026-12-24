"""Data helpers: download stock prices and turn them into daily returns."""

# yfinance fetches price history from Yahoo Finance; "yf" is its short nickname.
import yfinance as yf


# Downloads closing prices for one or more stocks.
# Inputs:  tickers (list of str, e.g. ["TCS.NS"]), start and end ("YYYY-MM-DD")
# Output:  table of closing prices (rows = dates, columns = tickers)
def get_prices(tickers, start, end):
    # ["Close"] keeps only the closing prices. The end date is NOT included.
    prices = yf.download(tickers, start=start, end=end, progress=False)["Close"]
    # dropna() removes any date on which at least one stock has no price.
    return prices.dropna()


# Converts prices into daily returns.
# Input:   prices (table or series of prices)
# Output:  daily returns, same shape but without the first row
def get_returns(prices):
    # pct_change() = today / yesterday - 1. The first row has no "yesterday",
    # so it is empty (NaN) and dropna() removes it.
    return prices.pct_change().dropna()