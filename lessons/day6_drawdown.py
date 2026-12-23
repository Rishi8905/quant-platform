import yfinance as yf
import matplotlib.pyplot as plt

tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

prices = yf.download(tickers, period="1y", progress=False)["Close"]
returns = prices.pct_change().dropna()

def drawdown_series(daily_returns):
    cumulative = (1 + daily_returns).cumprod()
    running_peak = cumulative.cummax()
    drawdown = cumulative / running_peak - 1
    return drawdown

portfolios = {
    "ICICI + TCS + RELIANCE": returns[["ICICIBANK.NS", "TCS.NS", "RELIANCE.NS"]].mean(axis=1),
    "TCS + INFY": returns[["TCS.NS", "INFY.NS"]].mean(axis=1),
}

plt.figure(figsize=(10, 5))
for name, r in portfolios.items():
    dd = drawdown_series(r)
    total = (1+r).prod()-1
    print(f"{name}: max drawdown: {dd.min():.2%}, total return: {total:.2%}")
    plt.plot(dd, label=name)

plt.title("Drawdown of two equal-weight portfolios")
plt.ylabel("Drawdown")
plt.legend()
plt.grid(True)
plt.show()

