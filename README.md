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

Edit `watchlist.csv`, one ticker per line. ASX shares end in `.AX` (for example `WES.AX`); US shares use their plain ticker (for example `AAPL`). The included list is an example only.

## Example output (demo data)

```
       market  last_price annual_return annual_volatility  beta max_drawdown
ticker
WES.AX    ASX       94.66         13.0%             26.9%  1.23       -40.8%
AAPL       US       29.23        -10.1%             29.5%  1.41       -72.4%
```

## Disclaimer

Educational project. Output is not financial advice.
