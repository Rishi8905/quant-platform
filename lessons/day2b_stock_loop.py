# ==========================================================
# DAY 2b: Looping over several stocks
# Topic: lists, for loops, f-strings, annualizing volatility
# ==========================================================

import yfinance as yf

# A list holds many items in order; each item here is a string (ticker code).
tickers = ["RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS"]

# A for loop repeats the indented block once for each item in the list.
# On each pass, `ticker` holds the current item.
for ticker in tickers:
    # progress=False hides the download progress bar.
    data = yf.download(ticker, period="6mo", progress=False)

    # .squeeze() turns the one-column table into a plain series (removes
    # the extra "Ticker" label that newer yfinance versions add).
    close = data["Close"].squeeze()

    # Daily returns; dropna() removes the first row, which is empty (NaN)
    # because day 1 has no previous day to compare with.
    returns = close.pct_change().dropna()

    avg = returns.mean()   # average daily return
    vol = returns.std()    # daily volatility

    # f-string: anything inside {...} is replaced by its value.
    #   :.4%  -> show as a percentage with 4 decimals
    #   :.2%  -> show as a percentage with 2 decimals
    # Annual volatility = daily volatility x sqrt(252),
    # where 252 = trading days in a year. ** 0.5 means "square root".
    print(f"{ticker}: avg daily return = {avg:.4%}, daily vol = {vol:.2%}, annual vol = {vol * 252 ** 0.5:.2%}")