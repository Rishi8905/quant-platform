# ==========================================================
# DAY 12: Regression and CAPM beta
# Topic: covariance, beta, alpha, R-squared, scatter plot
# ==========================================================

# numpy does the line fitting; matplotlib draws the chart
import numpy as np
import matplotlib.pyplot as plt

from quantlib.data import get_prices, get_returns

# ^NSEI is Yahoo's code for the NIFTY 50 index, our "market"
MARKET = "^NSEI"
STOCKS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

# Download stocks and market together so the dates line up
prices = get_prices(STOCKS + [MARKET], start="2025-01-01", end="2026-12-01")
returns = get_returns(prices)
market = returns[MARKET]


# Yearly risk-free rate, 0.055 = 5.5%
RISK_FREE_RATE = 0.055


# Fits the CAPM regression on excess returns.
# Inputs:  stock, market (daily returns), risk_free_rate (yearly)
# Output:  beta, alpha (daily), r_squared
def fit_beta(stock, market, risk_free_rate):
    # Convert the yearly rate to a daily one
    daily_rf = risk_free_rate / 252
    # y and x in the formulas: returns above the risk-free rate
    y = stock - daily_rf
    x = market - daily_rf
    # beta = Cov(x, y) / Var(x)
    beta = y.cov(x) / x.var()
    # alpha = average y - beta * average x
    alpha = y.mean() - beta * x.mean()
    # With one explanatory variable, R-squared = correlation squared
    r_squared = y.corr(x) ** 2
    return beta, alpha, r_squared


# Fit and print each stock
for name in STOCKS:
    beta, alpha, r2 = fit_beta(returns[name], market, RISK_FREE_RATE)
    print(f"{name:14} beta {beta:.2f}  alpha/day {alpha:.4%}  R2 {r2:.2f}")


# Picture one stock: each dot is one day
stock = returns["RELIANCE.NS"]
plt.scatter(market, stock, s=10)

# polyfit with degree 1 fits a straight line: it returns slope, then intercept
slope, intercept = np.polyfit(market, stock, 1)
plt.plot(market, intercept + slope * market, color="red")

plt.title(f"RELIANCE vs NIFTY 50 (beta {slope:.2f})")
plt.xlabel("Market daily return")
plt.ylabel("Stock daily return")
plt.show()