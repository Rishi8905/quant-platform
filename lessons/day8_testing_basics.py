# ==========================================================
# DAY 8: Testing basics
# Topic: assert, hand-calculated answers, floating-point error
# ==========================================================

import pandas as pd
from quantlib.metrics import total_return

# Tiny made-up returns: +10%, -50%, +20%
returns = pd.Series([0.10, -0.50, 0.20])

# What our function says
result = total_return(returns)

# What we worked out by hand: 1.10 * 0.50 * 1.20 - 1
expected = -0.34

print("result:", result)

# == demands an exact match, which decimals often fail
print("exactly equal?", result == expected)

# assert stops with an error if the condition is False.
# abs(...) is the size of the gap; 1e-9 means 0.000000001.
assert abs(result - expected) < 1e-9
print("check passed")