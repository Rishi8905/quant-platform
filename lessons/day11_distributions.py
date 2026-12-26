# ==========================================================
# DAY 11: Return distributions
# Topic: mean, std, skew, kurtosis, extreme days, histogram
# ==========================================================

# matplotlib draws charts
import matplotlib.pyplot as plt

# Your own functions from quantlib
from quantlib.data import get_prices, get_returns
from quantlib.portfolio import equal_weights, portfolio_returns

# The same five stocks as before
TICKERS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

# Download prices and turn them into daily returns
prices = get_prices(TICKERS, start="2025-01-01", end="2026-12-01")
returns = get_returns(prices)

# One daily return per date for the equal-weight portfolio
port = portfolio_returns(returns, equal_weights(returns))

# Centre and spread of the daily returns
mean = port.mean()
std = port.std()

# Shape: lopsidedness and heaviness of the tails
skew = port.skew()
kurt = port.kurt()

# Fraction of days more than 2 standard deviations from the mean
extreme = ((port - mean).abs() > 2 * std).mean()

# Print the results; .2% shows a number as a percentage
print(f"days: {len(port)}")
print(f"mean: {mean:.4%}  std: {std:.4%}")
print(f"skew: {skew:.2f}  excess kurtosis: {kurt:.2f}")
print(f"days beyond 2 std: {extreme:.2%}")
print(f"worst: {port.min():.2%}  best: {port.max():.2%}")

# idxmax() gives the date (label) of the largest value
best_day = port.idxmax()
# drop() returns a copy without that date
rest = port.drop(best_day)
# Compare the shape without the single best day
print("best day:", best_day.date())
print(f"skew: {rest.skew():.2f}  excess kurtosis: {rest.kurt():.2f}")

# Histogram: count the days falling in each of 40 return ranges
port.hist(bins=40)

# Label the chart and show it
plt.title("Daily returns, equal-weight portfolio")
plt.xlabel("Daily return")
plt.ylabel("Number of days")
plt.show()