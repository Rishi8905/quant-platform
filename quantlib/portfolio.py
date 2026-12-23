import pandas as pd

def equal_weights(returns):
    n = returns.shape[1]
    return pd.Series(1/n, index=returns.columns)

def custom_weights(returns, weigh_dict):
    weights =  pd.Series(weigh_dict).reindex(returns.columns).fillna(0)
    return weights / weights.sum()

def portfolio_returns(returns, weights):
    return returns.dot(weights)
