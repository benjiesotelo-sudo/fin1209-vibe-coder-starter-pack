from __future__ import annotations

from toolbox import data_loader
from toolbox.tests.conftest import make_synthetic_prices


def test_load_uses_cache_on_second_call(tmp_path, monkeypatch):
    monkeypatch.setattr(data_loader, "CACHE_DIR", tmp_path)

    calls = {"fetches": 0}

    def fake_fetch(ticker, period="6mo"):
        calls["fetches"] += 1
        return make_synthetic_prices(rows=60)

    monkeypatch.setattr(data_loader, "_fetch_from_yfinance", fake_fetch)

    first = data_loader.load("TEST")
    second = data_loader.load("TEST")

    assert calls["fetches"] == 1, "second load() should be served from cache, not fetched again"
    assert len(first) == len(second)
    assert (tmp_path / "TEST.csv").exists()


def test_load_raises_on_empty_result(tmp_path, monkeypatch):
    monkeypatch.setattr(data_loader, "CACHE_DIR", tmp_path)

    def fake_fetch(ticker, period="6mo"):
        return make_synthetic_prices(rows=0)

    monkeypatch.setattr(data_loader, "_fetch_from_yfinance", fake_fetch)

    try:
        data_loader.load("EMPTY")
        assert False, "expected a ValueError for an empty result"
    except ValueError:
        pass
