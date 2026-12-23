# ==========================================================
# DAY 2: Returns and volatility for one stock
# Topic: selecting a column, daily returns, mean and standard deviation
# ==========================================================

import yfinance as yf

# Download 6 months of prices for one stock.
data = yf.download("RELIANCE.NS", period="6mo")

# Pick one column from the table using square brackets and the column name.
# The Close price is the one quants use most.
close = data["Close"]

# pct_change() = (today - yesterday) / yesterday  -> the DAILY RETURN.
# Quants model returns (not prices) because returns behave more consistently.
returns = close.pct_change()

print(close.tail())
print(returns.tail())

# mean() = average daily return.
print("Average daily return:", returns.mean())

# std() = standard deviation of returns. In finance this is VOLATILITY,
# a measure of risk: higher value = the stock swings more.
print("Daily volatility:", returns.std())