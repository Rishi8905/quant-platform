import yfinance as yf


def get_prices(tickers, start, end):
    prices = yf.download(tickers, start=start, end=end, progress=False)["Close"]
    return prices.dropna()


def get_returns(prices):
    return prices.pct_change().dropna()