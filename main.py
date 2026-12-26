import pandas as pd

from pathlib import Path

from quantlib.plots import plot_growth, plot_drawdown, plot_rolling_vol
from quantlib.data import get_prices, get_returns
from quantlib.metrics import annual_volatility, sharpe_ratio, total_return, max_drawdown
from quantlib.portfolio import equal_weights, custom_weights, portfolio_returns

TICKERS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]

# Approximate yearly risk-free rate (Indian T-bills), 0.055 = 5.5%
RISK_FREE_RATE = 0.055

prices = get_prices(TICKERS, start="2025-01-01", end="2026-12-01")
returns = get_returns(prices)

portfolios = pd.DataFrame({
    "All 5 equal": portfolio_returns(returns, equal_weights(returns)),
    "ICICI + TCS": portfolio_returns(returns, custom_weights(returns, {"ICICIBANK.NS": 0.5, "TCS.NS": 0.5})),
    "TCS + INFY": portfolio_returns(returns, custom_weights(returns, {"TCS.NS": 0.5, "INFY.NS": 0.5})),
})

summary = pd.DataFrame({
    "total_return": total_return(portfolios),
    "annual_vol": annual_volatility(portfolios),
        # Sharpe ratio measured above the risk-free rate
    "sharpe": sharpe_ratio(portfolios, RISK_FREE_RATE),
    "max_drawdown": max_drawdown(portfolios),
})

print(summary.round(4))

Path("charts").mkdir(exist_ok=True)

plot_growth(portfolios, "charts/growth.png")
plot_drawdown(portfolios, "charts/drawdown.png")
plot_rolling_vol(portfolios, "charts/rolling_vol.png")

print("Charts saved to the charts folder.")