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
Run the tests with `python -m pytest -v`.
```

## Example results

Stocks: RELIANCE, TCS, INFY, HDFCBANK, ICICIBANK. Period: 2025-01-01 to 2026-11-30.

| Portfolio | Total return | Annual vol | Sharpe | Max drawdown |
|---|---|---|---|---|
| All 5 equal | -3.74% | 16.05% | -0.39 | -25.89% |
| ICICI + TCS | -2.47% | 17.72% | -0.30 | -25.72% |
| TCS + INFY | -31.43% | 26.17% | -0.85 | -48.66% |

![Drawdown](charts/drawdown.png)

## Risk-free rate

The Sharpe ratio uses a risk-free rate of **5.5% a year** (5.5% / 252 per day). This is a round approximation of Indian T-bill yields for the period, not a calculated average. For reference, the 91-day T-bill auction yield was 6.11% on 23 December 2026 ([Business Standard](https://www.business-standard.com/finance/news/rbi-rejects-bids-for-two-t-bills-as-liquidity-crunch-pushes-yields-higher-126122301119_1.html)).

## Key findings

- The equal-weight portfolio of all five stocks had the lowest volatility (16.05%), lower than any single stock, showing the benefit of diversification.
- TCS and INFY are highly correlated (0.78 over 1 year), so combining them gave little protection and produced the deepest drawdown (-48.66%).
- Diversification lowered volatility but did not remove drawdown in a broad market fall.

## Limitations

- Results use a single 23-month window, so rankings may change over other periods.
- Portfolios are assumed to be rebalanced to target weights every day, with no transaction costs.
- The risk-free rate is held constant at an approximate 5.5%, although actual yields changed during the period.
- Past performance is not predictive. This is a learning project, not investment advice.

## Next steps

Backtesting engine, options pricing (Black-Scholes, Monte Carlo) and portfolio optimization.