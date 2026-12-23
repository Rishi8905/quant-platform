import yfinance as yf
import matplotlib.pyplot as plt

tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

prices = yf.download(tickers, start="2025-01-01", end="2026-12-01", progress=False)["Close"]
returns = prices.pct_change().dropna()

portfolios = {
    "ICICI + TCS": returns[["ICICIBANK.NS", "TCS.NS"]].mean(axis=1),
    "TCS + INFY": returns[["TCS.NS", "INFY.NS"]].mean(axis=1),
}

plt.figure(figsize=(10, 5))
for name, r in portfolios.items():
    rolling_vol = r.rolling(window=63).std() * 252 ** 0.5
    print(f"{name}: lowest = {rolling_vol.min():.2%}, highest = {rolling_vol.max():.2%} on {rolling_vol.idxmax().date()}")
    plt.plot(rolling_vol, label=name)

plt.title("63-day rolling annualized volatility")
plt.ylabel("Annualized volatility")
plt.legend()
plt.grid(True)
plt.show()