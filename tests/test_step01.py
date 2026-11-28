"""Tests for step01_prices.py. Run with:  pytest"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from step01_prices import annual_return, beta, max_drawdown, market_of


def test_market_of():
    assert market_of("WES.AX") == "ASX"
    assert market_of("AAPL") == "US"


def test_beta_of_market_against_itself_is_one():
    rng = np.random.default_rng(0)
    market = pd.Series(100 * np.cumprod(1 + rng.normal(0, 0.01, 500)))
    assert abs(beta(market, market) - 1) < 1e-9


def test_annual_return_doubles_in_one_year():
    prices = pd.Series(np.linspace(100, 200, 253))   # 252 steps = one year
    assert abs(annual_return(prices) - (2 ** (252 / 253) - 1)) < 1e-9


def test_max_drawdown():
    prices = pd.Series([100, 120, 60, 90])           # peak 120, low 60 -> -50%
    assert max_drawdown(prices) == -0.5
