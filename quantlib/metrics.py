TRADING_DAYS = 252


def annual_volatility(returns):
    return returns.std() * TRADING_DAYS ** 0.5


def sharpe_ratio(returns):
    return (returns.mean() / returns.std()) * TRADING_DAYS ** 0.5


def total_return(returns):
    return (1 + returns).prod() - 1


def drawdown_series(returns):
    cumulative = (1 + returns).cumprod()
    running_peak = cumulative.cummax()
    return cumulative / running_peak - 1


def max_drawdown(returns):
    return drawdown_series(returns).min()


def rolling_volatility(returns, window=21):
    return returns.rolling(window=window).std() * TRADING_DAYS ** 0.5