"""Risk and return measures.

Each function accepts daily returns as a Series (one portfolio) or a
DataFrame (one column per portfolio, giving one answer per column).
"""

# Approximate number of trading days in a year, used to annualize.
TRADING_DAYS = 252


# Annualized volatility (how much returns swing).
# Input:   returns (daily returns)
# Output:  a number, or one number per column
def annual_volatility(returns):
    # std() is the daily volatility; risk grows with the square root of time.
    return returns.std() * TRADING_DAYS ** 0.5


# Annualized Sharpe ratio (excess return per unit of risk).
# Inputs:  returns (daily returns), risk_free_rate (yearly, 0.055 = 5.5%)
# Output:  a number, or one number per column
def sharpe_ratio(returns, risk_free_rate=0.0):
    # Rough daily rate: yearly rate spread over the trading days
    daily_rf = risk_free_rate / TRADING_DAYS
    # Return earned above the risk-free rate, day by day
    excess = returns - daily_rf
    return (excess.mean() / excess.std()) * TRADING_DAYS ** 0.5


# Return over the whole period, with compounding.
# Input:   returns (daily returns)
# Output:  a number, e.g. 0.10 means +10%
def total_return(returns):
    # (1 + r) is each day's growth factor; prod() multiplies them all.
    return (1 + returns).prod() - 1


# Drawdown on every date: how far below the highest value so far.
# Input:   returns (daily returns)
# Output:  series or table of values <= 0, e.g. -0.20 means 20% below the peak
def drawdown_series(returns):
    # Value of 1 rupee over time.
    cumulative = (1 + returns).cumprod()
    # Highest value so far, never below the starting 1 rupee
    running_peak = cumulative.cummax().clip(lower=1)
    return cumulative / running_peak - 1


# Worst drawdown in the period.
# Input:   returns (daily returns)
# Output:  a number <= 0, or one per column
def max_drawdown(returns):
    # Drawdowns are negative, so the worst one is the minimum.
    return drawdown_series(returns).min()


# Volatility measured over a moving window, annualized.
# Inputs:  returns (daily returns), window (days, default 21 = about 1 month)
# Output:  series or table; the first window-1 values are empty (NaN)
def rolling_volatility(returns, window=21):
    # rolling() slides the window along the dates; std() is taken inside it.
    return returns.rolling(window=window).std() * TRADING_DAYS ** 0.5