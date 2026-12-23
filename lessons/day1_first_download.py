import yfinance as yf

data = yf.download("RELIANCE.NS", period="1mo")
print(data.tail())