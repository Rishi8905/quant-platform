# ==========================================================
# DAY 6: Drawdown
# Topic: running maximum, maximum drawdown, looping over a dictionary
# ==========================================================

import yfinance as yf
import matplotlib.pyplot as plt

tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

prices = yf.download(tickers, period="1y", progress=False)["Close"]
returns = prices.pct_change().dropna()


def drawdown_series(daily_returns):
    """Return the drawdown at each date: how far below the previous peak.

    0 means a new high; -0.20 means 20% below the best value so far.
    """
    # Growth of 1 rupee over time.
    cumulative = (1 + daily_returns).cumprod()
    # cummax() = highest value reached so far (it never goes down).
    running_peak = cumulative.cummax()
    # Compare today's value with the best value so far.
    return cumulative / running_peak - 1


# Dictionary: portfolio name -> its daily-return series.
portfolios = {
    "ICICI + TCS": returns[["ICICIBANK.NS", "TCS.NS"]].mean(axis=1),
    "TCS + INFY": returns[["TCS.NS", "INFY.NS"]].mean(axis=1),
}

plt.figure(figsize=(10, 5))

# .items() gives each key and value together when looping a dictionary.
for name, r in portfolios.items():
    dd = drawdown_series(r)
    # Total return: multiply all daily growth factors, then subtract 1.
    total = (1 + r).prod() - 1
    # Maximum drawdown = the most negative drawdown, so we use min().
    print(f"{name}: max drawdown = {dd.min():.2%}, total return = {total:.2%}")
    plt.plot(dd, label=name)

plt.title("Drawdown of two equal-weight portfolios")
plt.ylabel("Drawdown")
plt.legend()
plt.grid(True)
plt.show()