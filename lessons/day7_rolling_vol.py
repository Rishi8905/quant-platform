# ==========================================================
# DAY 7: Rolling volatility
# Topic: moving windows, fixed dates, volatility clustering
# ==========================================================

import yfinance as yf
import matplotlib.pyplot as plt

tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

# Fixed start/end dates make results reproducible (period="1y" shifts daily).
# The end date itself is excluded.
prices = yf.download(tickers, start="2025-01-01", end="2026-12-01", progress=False)["Close"]
returns = prices.pct_change().dropna()

portfolios = {
    "ICICI + TCS": returns[["ICICIBANK.NS", "TCS.NS"]].mean(axis=1),
    "TCS + INFY": returns[["TCS.NS", "INFY.NS"]].mean(axis=1),
}

plt.figure(figsize=(10, 5))
for name, r in portfolios.items():
    # rolling(window=21): slide a 21-day window (about 1 trading month) along
    # the series; std() then gives the volatility inside each window.
    # The first 20 values are NaN (not enough history yet).
    # Multiplying by sqrt(252) annualizes it.
    # Try window=63 (about 3 months): smoother but slower to react.
    rolling_vol = r.rolling(window=21).std() * 252 ** 0.5

    # min()/max() ignore NaN; idxmax() returns the DATE of the maximum.
    print(f"{name}: lowest = {rolling_vol.min():.2%}, highest = {rolling_vol.max():.2%} on {rolling_vol.idxmax().date()}")
    plt.plot(rolling_vol, label=name)

plt.title("21-day rolling annualized volatility")
plt.ylabel("Annualized volatility")
plt.legend()
plt.grid(True)
plt.show()