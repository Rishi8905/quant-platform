# ==========================================================
# DAY 10: Drawdown from the starting value
# Topic: finding a bug, clip()
# ==========================================================

import pandas as pd

# Lose 10% on day one, then gain 5%
returns = pd.Series([-0.10, 0.05])

# Value of 1 rupee after each day: 0.90, then 0.945
cumulative = (1 + returns).cumprod()

# Old peak: highest value so far, ignoring the starting rupee
old_peak = cumulative.cummax()

# New peak: never allowed to be below the starting value of 1
new_peak = old_peak.clip(lower=1)

# Drawdown = how far below the peak, both ways
print("old:", (cumulative / old_peak - 1).round(4).tolist())
print("new:", (cumulative / new_peak - 1).round(4).tolist())