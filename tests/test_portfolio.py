# ==========================================================
# Tests for quantlib/portfolio.py
# Topic: checking that bad input raises an error
# ==========================================================

import pandas as pd
import pytest

from quantlib.portfolio import custom_weights


# A misspelled ticker must raise an error. No inputs; passes or fails.
def test_custom_weights_rejects_unknown_ticker():
    # A tiny one-day table with two stocks
    returns = pd.DataFrame({"TCS.NS": [0.01], "INFY.NS": [0.02]})
    # pytest.raises passes only if the code inside raises ValueError
    with pytest.raises(ValueError):
        custom_weights(returns, {"TCS": 1, "INFY.NS": 1})