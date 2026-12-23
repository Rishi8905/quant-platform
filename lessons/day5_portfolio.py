import yfinance as yf
import matplotlib.pyplot as plt

tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

prices = yf.download(tickers, period="1y", progress=False)["Close"]
returns = prices.pct_change().dropna()

port_a = returns[["ICICIBANK.NS", "TCS.NS"]].mean(axis=1)
port_b = returns[["TCS.NS", "INFY.NS"]].mean(axis=1)

for name, r in [("ICICI Bank + TCS", port_a), ("TCS + Infosys", port_b)]:
    print(name, "annual vol", round(r.std() * 252**0.5, 4))

cum_a = (1 + port_a).cumprod()
cum_b = (1 + port_b).cumprod()

plt.figure(figsize=(10, 5))
plt.plot(cum_a, label="ICICI + TCS")
plt.plot(cum_b, label="TCS + INFY")
plt.title("Growth of 1 rupee: two equal-weight portfolios")
plt.ylabel("Portfolio value")
plt.legend()
plt.grid(True)
plt.show()
