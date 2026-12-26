# ==========================================================
# DAY 9: Risk-free rate
# Topic: excess returns, default arguments, Sharpe ratio
# ==========================================================

import pandas as pd

TRADING_DAYS = 252

# Two made-up daily returns: 1% and 3%
returns = pd.Series([0.01, 0.03])


# Annualized Sharpe ratio above a risk-free rate.
# Inputs:  returns (daily returns), risk_free_rate (yearly, default 0)
# Output:  a number
def sharpe(returns, risk_free_rate=0.0):
    # Turn the yearly rate into a rough daily rate
    daily_rf = risk_free_rate / TRADING_DAYS
    # Subtract it from every day's return
    excess = returns - daily_rf
    # Same formula as before, now on the excess returns
    return excess.mean() / excess.std() * TRADING_DAYS ** 0.5


# No rate given, so the default 0.0 is used
print(round(sharpe(returns), 3))

# 2.52 means 252% a year: unrealistic, but it is exactly 1% a day
print(round(sharpe(returns, risk_free_rate=2.52), 3))