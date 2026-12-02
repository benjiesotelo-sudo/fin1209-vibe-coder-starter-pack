"""Optional data loader scaffold.

Fetches US stock price data, caches it locally, and returns adjusted
OHLCV prices (splits and dividends applied). Swap the fetch function
for a different free source if you want, keep load() returning the
same shape: a DataFrame indexed by trading-day date with
Open/High/Low/Close/Volume columns.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

CACHE_DIR = Path(__file__).resolve().parent.parent / "data_cache"
CACHE_MAX_AGE_HOURS = 20


def _cache_path(ticker: str) -> Path:
    return CACHE_DIR / f"{ticker.upper()}.csv"


def _cache_is_fresh(path: Path) -> bool:
    if not path.exists():
        return False
    age_hours = (pd.Timestamp.now() - pd.Timestamp(path.stat().st_mtime, unit="s")).total_seconds() / 3600
    return age_hours < CACHE_MAX_AGE_HOURS


def _fetch_from_yfinance(ticker: str, period: str = "6mo") -> pd.DataFrame:
    import yfinance as yf

    df = yf.download(ticker, period=period, interval="1d", auto_adjust=True, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.index.name = "Date"
    return df[["Open", "High", "Low", "Close", "Volume"]]


def load(ticker: str, period: str = "6mo", force_refresh: bool = False) -> pd.DataFrame:
    """Load adjusted daily OHLCV data for a ticker, using a local cache.

    Trading days only, splits and dividends already applied (adjusted
    prices), missing days simply are not present in the index.
    """
    CACHE_DIR.mkdir(exist_ok=True)
    path = _cache_path(ticker)

    if not force_refresh and _cache_is_fresh(path):
        return pd.read_csv(path, index_col="Date", parse_dates=True)

    df = _fetch_from_yfinance(ticker, period=period)
    if df.empty:
        raise ValueError(f"No data returned for ticker {ticker!r}. Check the symbol and your network.")

    df.to_csv(path)
    return df


if __name__ == "__main__":
    tickers = sys.argv[1:] or ["AAPL"]
    for t in tickers:
        was_cached = _cache_is_fresh(_cache_path(t))
        data = load(t)
        print(f"{t}: {len(data)} rows, {data.index.min().date()} to {data.index.max().date()}, "
              f"{'served from cache' if was_cached else 'fetched fresh'}")
        print(data.tail(3))
