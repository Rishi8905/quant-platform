# Quant Platform

A Python toolkit for analyzing the risk and return of Indian equities (NSE) and equal-weight or custom-weight portfolios. Built from scratch while learning quantitative finance.

## What it does

- Downloads daily prices for NSE stocks (via `yfinance`)
- Computes returns, annualized volatility, Sharpe ratio, total return, maximum drawdown and rolling volatility
- Builds portfolios from equal or custom weights
- Saves charts of portfolio growth, drawdown and rolling volatility

## Project structure

```
quantlib/
  data.py        # download prices, compute returns
  metrics.py     # volatility, Sharpe, drawdown, rolling volatility
  portfolio.py   # portfolio weights and portfolio returns
  plots.py       # chart functions
main.py          # runs the full analysis
lessons/         # step-by-step learning scripts
```

## How to run

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Example results

Stocks: RELIANCE, TCS, INFY, HDFCBANK, ICICIBANK. Period: 2025-01-01 to 2026-11-30.

| Portfolio | Total return | Annual vol | Sharpe | Max drawdown |
|---|---|---|---|---|
| All 5 equal | -3.74% | 16.05% | -0.05 | -25.89% |
| ICICI + TCS | -2.47% | 17.72% | 0.01 | -25.72% |
| TCS + INFY | -31.43% | 26.17% | -0.64 | -48.66% |

![Drawdown](charts/drawdown.png)

## Key findings

- The equal-weight portfolio of all five stocks had the lowest volatility (16.05%), lower than any single stock, showing the benefit of diversification.
- TCS and INFY are highly correlated (0.78 over 1 year), so combining them gave little protection and produced the deepest drawdown (-48.66%).
- Diversification lowered volatility but did not remove drawdown in a broad market fall.

## Limitations

- Results use a single 23-month window, so rankings may change over other periods.
- Portfolios are assumed to be rebalanced to target weights every day, with no transaction costs.
- The Sharpe ratio ignores the risk-free rate.
- Past performance is not predictive. This is a learning project, not investment advice.

## Next steps

Backtesting engine, options pricing (Black-Scholes, Monte Carlo) and portfolio optimization.