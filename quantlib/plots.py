"""Chart functions. Each one draws a chart and saves it as an image file."""

# pyplot is matplotlib's plotting interface.
import matplotlib.pyplot as plt

# Reuse the calculations from metrics.py instead of repeating them.
from quantlib.metrics import drawdown_series, rolling_volatility


# Saves a finished chart and frees its memory.
# Inputs:  ax (the chart area), path (file name to save to)
# Output:  nothing returned; writes an image file
# The leading underscore means "for use inside this file only".
def _save(ax, path):
    # dpi sets sharpness; bbox_inches="tight" trims empty margins.
    ax.figure.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(ax.figure)


# Chart of how 1 rupee grows over time.
# Inputs:  returns (daily returns), path (image file)
# Output:  saves the chart
def plot_growth(returns, path):
    # cumprod() compounds the daily growth factors.
    growth = (1 + returns).cumprod()
    # pandas .plot() draws one line per column and returns the chart area.
    ax = growth.plot(figsize=(10, 5), grid=True, title="Growth of 1 rupee")
    ax.set_ylabel("Portfolio value")
    _save(ax, path)


# Chart of drawdown over time.
# Inputs:  returns (daily returns), path (image file)
# Output:  saves the chart
def plot_drawdown(returns, path):
    ax = drawdown_series(returns).plot(figsize=(10, 5), grid=True, title="Drawdown")
    ax.set_ylabel("Drawdown")
    _save(ax, path)


# Chart of rolling annualized volatility.
# Inputs:  returns (daily returns), path (image file), window (days)
# Output:  saves the chart
def plot_rolling_vol(returns, path, window=21):
    # The f-string puts the window length into the title.
    ax = rolling_volatility(returns, window).plot(
        figsize=(10, 5), grid=True, title=f"{window}-day rolling annualized volatility"
    )
    ax.set_ylabel("Annualized volatility")
    _save(ax, path)