# ==========================================================
# DAY 5: Portfolios and plotting
# Topic: equal-weight portfolios, cumulative returns, matplotlib
# ==========================================================

import yfinance as yf
import matplotlib.pyplot as plt

tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

prices = yf.download(tickers, period="1y", progress=False)["Close"]
returns = prices.pct_change().dropna()

# Select two columns with DOUBLE brackets (outer = selection, inner = list).
# mean(axis=1) averages across the columns for each date, giving the daily
# return of a 50/50 equal-weight portfolio.
# (axis=0 would average down each column instead.)
port_a = returns[["ICICIBANK.NS", "TCS.NS"]].mean(axis=1)
port_b = returns[["TCS.NS", "INFY.NS"]].mean(axis=1)

# Loop over a list of (name, series) pairs; each pass unpacks one pair.
for name, r in [("ICICI + TCS", port_a), ("TCS + INFY", port_b)]:
    print(name, "annual vol:", round(r.std() * 252 ** 0.5, 4))

# Cumulative growth of 1 rupee: (1 + daily return) is the growth factor for
# each day, and cumprod() multiplies the factors together (compounding).
cum_a = (1 + port_a).cumprod()
cum_b = (1 + port_b).cumprod()

# --- Chart ---
plt.figure(figsize=(10, 5))          # canvas size (width, height)
plt.plot(cum_a, label="ICICI + TCS") # one line per portfolio
plt.plot(cum_b, label="TCS + INFY")
plt.title("Growth of 1 rupee: two equal-weight portfolios")
plt.ylabel("Portfolio value")
plt.legend()                         # show line labels
plt.grid(True)
plt.show()                           # open the chart window