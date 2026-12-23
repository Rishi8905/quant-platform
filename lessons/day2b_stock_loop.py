import yfinance as yf

tickers = ["RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS"]

for ticker in tickers:
    data = yf.download(ticker, period="6mo", progress=False)
    close = data["Close"].squeeze()
    returns = close.pct_change().dropna()
    avg = returns.mean()
    vol = returns.std()
    print(f"{ticker}: avg daily return = {avg:.4%}, daily vol = {vol:.2%}, annual vol = {vol * 252 ** 0.5:.2%}")