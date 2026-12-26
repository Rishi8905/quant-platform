# ==========================================================
# DAY 8: Tests for quantlib/metrics.py
# Topic: pytest, approx, one test per function
# ==========================================================

import pandas as pd
import pytest

from quantlib.metrics import (
    annual_volatility,
    sharpe_ratio,
    total_return,
    drawdown_series,
    max_drawdown,
    rolling_volatility,
)


# Checks compounding. No inputs; passes or fails.
def test_total_return():
    returns = pd.Series([0.10, -0.50, 0.20])
    # approx() allows for tiny floating-point differences
    assert total_return(returns) == pytest.approx(-0.34)


# Checks annualized volatility. No inputs; passes or fails.
def test_annual_volatility():
    returns = pd.Series([0.01, 0.03])
    # mean 0.02; sample variance = 0.01^2 + 0.01^2 = 0.0002
    expected = 0.0002 ** 0.5 * 252 ** 0.5
    assert annual_volatility(returns) == pytest.approx(expected)


# Checks the Sharpe ratio. No inputs; passes or fails.
def test_sharpe_ratio():
    returns = pd.Series([0.01, 0.03])
    # mean/std = 0.02 / sqrt(0.0002) = sqrt(2); times sqrt(252) = sqrt(504)
    assert sharpe_ratio(returns) == pytest.approx(504 ** 0.5)


# Checks drawdown on every date. No inputs; passes or fails.
def test_drawdown_series():
    returns = pd.Series([0.10, -0.50, 0.20])
    # value: 1.10, 0.55, 0.66; the peak stays at 1.10
    result = drawdown_series(returns).tolist()
    assert result == pytest.approx([0.0, -0.5, -0.4])


# Checks the worst drawdown. No inputs; passes or fails.
def test_max_drawdown():
    returns = pd.Series([0.10, -0.50, 0.20])
    assert max_drawdown(returns) == pytest.approx(-0.5)


# Checks the moving window. No inputs; passes or fails.
def test_rolling_volatility():
    returns = pd.Series([0.01, 0.03, 0.01])
    result = rolling_volatility(returns, window=2)
    # The first value is empty: a 2-day window needs 2 days
    assert pd.isna(result.iloc[0])
    # Both full windows hold 0.01 and 0.03, so both match the earlier answer
    expected = 0.0002 ** 0.5 * 252 ** 0.5
    assert result.iloc[1:].tolist() == pytest.approx([expected, expected])

    # Checks the Sharpe ratio with a risk-free rate. No inputs; passes or fails.
def test_sharpe_ratio_with_risk_free_rate():
    returns = pd.Series([0.01, 0.03])
    # 2.52 a year = 0.01 a day, so excess returns are 0.00 and 0.02
    result = sharpe_ratio(returns, risk_free_rate=2.52)
    # mean/std = 0.01 / sqrt(0.0002); times sqrt(252) = sqrt(126)
    assert result == pytest.approx(126 ** 0.5)

# A loss on day one must count as drawdown. No inputs; passes or fails.
def test_max_drawdown_counts_first_day():
    returns = pd.Series([-0.10, 0.05])
    # The worst point is 0.90, which is 10% below the starting 1
    assert max_drawdown(returns) == pytest.approx(-0.10)