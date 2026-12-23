import matplotlib.pyplot as plt

from quantlib.metrics import drawdown_series, rolling_volatility


def _save(ax, path):
    ax.figure.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(ax.figure)


def plot_growth(returns, path):
    growth = (1 + returns).cumprod()
    ax = growth.plot(figsize=(10, 5), grid=True, title="Growth of 1 rupee")
    ax.set_ylabel("Portfolio value")
    _save(ax, path)


def plot_drawdown(returns, path):
    ax = drawdown_series(returns).plot(figsize=(10, 5), grid=True, title="Drawdown")
    ax.set_ylabel("Drawdown")
    _save(ax, path)


def plot_rolling_vol(returns, path, window=21):
    ax = rolling_volatility(returns, window).plot(
        figsize=(10, 5), grid=True, title=f"{window}-day rolling annualized volatility"
    )
    ax.set_ylabel("Annualized volatility")
    _save(ax, path)