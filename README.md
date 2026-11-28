# Share Valuation Engine

A Python tool for analysing ASX and US shares: risk measures, intrinsic valuation (DDM and DCF), Monte Carlo uncertainty analysis, and financial quality scores.

**Status:** Milestone 1 of 6 (prices and risk). See [PLAN.md](PLAN.md) for the roadmap and [LEARNING.md](LEARNING.md) for the accompanying Python learning path.

## Run it in your browser (no installation)

1. On this repository's GitHub page, tap **Code → Codespaces → Create codespace on main**.
2. When the editor opens, run these in the terminal at the bottom:

```bash
pip install -r requirements.txt
python step01_prices.py --demo    # made-up prices, always works
python step01_prices.py           # real prices from Yahoo Finance
pytest                            # run the tests
```

## Choose your shares

Edit `watchlist.csv`. Each row has a ticker, a type (`company` or `etf`) and a name. ASX tickers end in `.AX` (for example `CBA.AX`); US tickers are written plainly (for example `AAPL`).

Every holding receives the risk analysis. Valuation models (DDM, DCF) and quality scores apply only to rows of type `company`, because an ETF is a basket of companies rather than a business with its own dividends and cash flows.

## Example output (demo data)

```
       market  last_price annual_return annual_volatility  beta max_drawdown
ticker
CBA.AX    ASX       94.66         13.0%             26.9%  1.23       -40.8%
NDQ.AX    ASX       29.23        -10.1%             29.5%  1.41       -72.4%
```

## Disclaimer

Educational project. Output is not financial advice.
