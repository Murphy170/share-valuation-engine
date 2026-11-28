"""
Step 1: Download share prices and measure risk.

For every share in watchlist.csv this script reports:
  - annual return      how much the share grew per year, on average (CAGR)
  - annual volatility  how much the price swings, scaled to one year
  - beta               how much the share moves when its market moves
  - max drawdown       the worst fall from a peak, e.g. -35% means it once lost 35%

Run it:
    python step01_prices.py           # real prices from Yahoo Finance
    python step01_prices.py --demo    # made-up prices, works offline
"""

import sys                   # lets us read command-line options like --demo
from pathlib import Path     # a tidy way to handle file and folder paths

import numpy as np           # fast maths on arrays of numbers
import pandas as pd          # tables of data (like data.frame in R)

TRADING_DAYS = 252           # roughly how many days markets are open per year

# Each share is compared against the index of its own market.
MARKET_INDEX = {"ASX": "^AXJO",   # S&P/ASX 200
                "US": "^GSPC"}    # S&P 500


def market_of(ticker: str) -> str:
    """ASX tickers end in '.AX' on Yahoo Finance; everything else we treat as US."""
    return "ASX" if ticker.endswith(".AX") else "US"


def load_watchlist(path: str = "watchlist.csv") -> list[str]:
    """Read the tickers we care about from a CSV file with a 'ticker' column."""
    table = pd.read_csv(path)
    return table["ticker"].str.strip().tolist()


def download_prices(tickers: list[str], period: str = "5y") -> pd.DataFrame:
    """
    Download daily closing prices, adjusted for dividends and splits.
    Returns a table: one row per date, one column per ticker.
    """
    import yfinance as yf    # imported here so --demo works even without yfinance
    data = yf.download(tickers, period=period, auto_adjust=True, progress=False)
    return data["Close"]


def demo_prices(tickers: list[str], years: int = 5, seed: int = 42) -> pd.DataFrame:
    """
    Make up realistic-looking prices so the script can run offline.
    Each share's daily return = beta x market return + its own random noise.
    """
    rng = np.random.default_rng(seed)           # seeded, so results repeat
    n = years * TRADING_DAYS
    dates = pd.bdate_range(end="2026-11-27", periods=n)

    market_returns = {m: rng.normal(0.0003, 0.010, n) for m in MARKET_INDEX}
    columns = {}
    for m, index_ticker in MARKET_INDEX.items():
        columns[index_ticker] = 100 * np.cumprod(1 + market_returns[m])
    for t in tickers:
        if t in columns:
            continue
        beta = rng.uniform(0.6, 1.5)
        own_noise = rng.normal(0.0001, 0.012, n)
        daily = beta * market_returns[market_of(t)] + own_noise
        columns[t] = 50 * np.cumprod(1 + daily)
    return pd.DataFrame(columns, index=dates)


def annual_return(prices: pd.Series) -> float:
    """Compound annual growth rate: the steady yearly rate that gets you from start to end."""
    prices = prices.dropna()
    years = len(prices) / TRADING_DAYS
    return (prices.iloc[-1] / prices.iloc[0]) ** (1 / years) - 1


def annual_volatility(prices: pd.Series) -> float:
    """Standard deviation of daily returns, scaled up to a year (multiply by sqrt of 252)."""
    daily_returns = prices.dropna().pct_change().dropna()
    return daily_returns.std() * np.sqrt(TRADING_DAYS)


def beta(stock: pd.Series, market: pd.Series) -> float:
    """
    Beta = covariance(stock, market) / variance(market), using daily returns.
    1.0 moves with the market; 1.5 swings 50% more; 0.5 swings half as much.
    """
    both = pd.concat([stock, market], axis=1).dropna().pct_change().dropna()
    stock_r, market_r = both.iloc[:, 0], both.iloc[:, 1]
    return stock_r.cov(market_r) / market_r.var()


def max_drawdown(prices: pd.Series) -> float:
    """The largest percentage fall from any previous peak."""
    prices = prices.dropna()
    running_peak = prices.cummax()
    return (prices / running_peak - 1).min()


def risk_summary(prices: pd.DataFrame, tickers: list[str]) -> pd.DataFrame:
    """Build one row of risk measures per ticker."""
    rows = []
    for t in tickers:
        if t not in prices or prices[t].dropna().empty:
            print(f"  No data for {t}, skipping it.")
            continue
        index_ticker = MARKET_INDEX[market_of(t)]
        rows.append({
            "ticker": t,
            "market": market_of(t),
            "last_price": round(prices[t].dropna().iloc[-1], 2),
            "annual_return": annual_return(prices[t]),
            "annual_volatility": annual_volatility(prices[t]),
            "beta": beta(prices[t], prices[index_ticker]) if index_ticker in prices else np.nan,
            "max_drawdown": max_drawdown(prices[t]),
        })
    if not rows:
        return pd.DataFrame()
    return pd.DataFrame(rows).set_index("ticker")


def main() -> None:
    demo = "--demo" in sys.argv
    tickers = load_watchlist()
    everything = tickers + list(MARKET_INDEX.values())   # we also need the two indexes

    print("Using made-up demo prices." if demo else "Downloading prices from Yahoo Finance...")
    prices = demo_prices(tickers) if demo else download_prices(everything)

    summary = risk_summary(prices, tickers)
    if summary.empty:
        print("\nNo price data came back. Check your internet connection and tickers,")
        print("or try:  python step01_prices.py --demo")
        return

    # Show percentages nicely when printing, but keep raw numbers in the CSV.
    shown = summary.copy()
    for col in ["annual_return", "annual_volatility", "max_drawdown"]:
        shown[col] = shown[col].map(lambda x: f"{x:.1%}")
    shown["beta"] = shown["beta"].map(lambda x: f"{x:.2f}")
    print()
    print(shown.to_string())

    Path("output").mkdir(exist_ok=True)
    summary.to_csv("output/risk_summary.csv")
    print("\nSaved to output/risk_summary.csv")


if __name__ == "__main__":   # only run main() when this file is run directly
    main()
