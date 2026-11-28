# Project Plan: Share Valuation Engine

## Objective

Build a Python tool that estimates what ASX and US shares are worth, how uncertain that estimate is, and how financially sound each company is. The tool supports investment decisions with evidence; it does not make them.

The core output, for each share on a watchlist, is a statement of the form:

> *WES.AX trades at $72.10. Across 10,000 simulated valuations, the median intrinsic value is $68.40, and 38% of simulations exceed the current price. Piotroski F-score: 7/9.*

## Scope

**In scope**
- Ordinary shares listed on the ASX and US exchanges
- Intrinsic valuation: Dividend Discount Model (DDM) and Discounted Cash Flow (DCF)
- Discount rates from the Capital Asset Pricing Model (CAPM)
- Monte Carlo simulation over valuation inputs (growth, discount rate, margins)
- Quality and risk measures: volatility, beta, maximum drawdown, Piotroski F-score, Altman Z-score
- A scheduled daily run and a simple results dashboard

**Current watchlist:** seven ASX holdings: three companies (CBA, MFG, SFR) and four ETFs (NDQ, STW, VAP, VDHG). ETFs receive risk analysis only; valuation models and quality scores apply to the companies.

**Out of scope**
- Options pricing and trading
- Automated buying or selling
- Price prediction

## Design principles

1. **Small, tested steps.** Each step produces something that runs.
2. **Honest about limits.** Every model states its assumptions and where it fails.
3. **Readable code.** Clear names and comments over cleverness.

## Milestones

| # | Milestone | Done when | Target |
|---|---|---|---|
| 1 | Prices and risk | Script downloads five years of prices for the watchlist and reports annual return, volatility, beta and maximum drawdown | Early December |
| 2 | Dividend Discount Model | Gordon growth valuation for dividend-paying shares, with CAPM discount rate | Mid December |
| 3 | DCF model | Free-cash-flow valuation for any company, with a sensitivity table | Late December |
| 4 | Monte Carlo valuation | 10,000-run simulation over DDM/DCF inputs; distribution chart and probability above current price | Mid January |
| 5 | Quality scores | Piotroski F-score and Altman Z-score from financial statements | Late January |
| 6 | Automation and dashboard | Daily scheduled run; results page; README written for recruiters; repository made public | February |

## Known risks

- **Data quality.** The `yfinance` library is free but unofficial and occasionally breaks. ASX fundamental data is patchier than US data. Mitigation: isolate all data access in one module so the source can be replaced.
- **Model risk.** DDM is unsuitable for companies that pay little or no dividend; DCF is highly sensitive to terminal growth and discount rate assumptions. Mitigation: report ranges, not single values.
- **Ticker changes.** Magellan (MFG) is due to be renamed Barrenjoey Group (BJY); the watchlist must be updated when the new code takes effect.
- **Market efficiency.** Public-information models are unlikely to produce consistent excess returns. The tool's value lies in disciplined analysis and risk awareness.

## Disclaimer

This is an educational project. Its output is not financial advice.
