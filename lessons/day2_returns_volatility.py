import yfinance as yf

data = yf.download("RELIANCE.NS", period="6mo")

close = data["Close"]
returns = close.pct_change()

print(close.tail())
print(returns.tail())
print("Average daily return:", returns.mean())
print("Daily volatility:", returns.std())