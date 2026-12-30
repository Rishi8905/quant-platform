"""Portfolio weights and portfolio returns."""

# pandas provides Series (a labelled column) and DataFrame (a table).
import pandas as pd

# Gives every stock the same weight.
# Input:   returns (table with one column per stock)
# Output:  series of weights, labelled by ticker, adding up to 1
def equal_weights(returns):
    # shape is (rows, columns), so shape[1] is the number of stocks.
    n = returns.shape[1]
    # One value 1/n repeated for each column name.
    return pd.Series(1/n, index=returns.columns)

# Builds weights from your own choices.
# Inputs:  returns (table of stock returns), weigh_dict ({ticker: weight})
# Output:  series of weights in the same order as the columns, adding up to 1
def custom_weights(returns, weigh_dict):
    # Tickers you typed that are not columns in the returns table
    unknown = set(weigh_dict) - set(returns.columns)
    # An empty set counts as False, so this runs only if something is unknown
    if unknown:
        # raise stops the function and reports what went wrong
        raise ValueError(f"Unknown tickers: {sorted(unknown)}")
    # reindex() lines the weights up with the columns; stocks you did not
    # mention become NaN, and fillna(0) gives them zero weight.
    weights = pd.Series(weigh_dict).reindex(returns.columns).fillna(0)
    # Rescale so the weights add to 1 (e.g. 1 and 1 become 0.5 and 0.5).
    return weights / weights.sum()

# Daily return of the whole portfolio.
# Inputs:  returns (table of stock returns), weights (series by ticker)
# Output:  series with one portfolio return per date
def portfolio_returns(returns, weights):
    # dot() = sum of (stock return x weight) for each date. Using the same
    # weights every day assumes daily rebalancing.
    return returns.dot(weights)