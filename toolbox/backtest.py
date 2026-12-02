"""Optional backtest scaffold.

Walk-forward split, a naive buy-and-hold baseline, and the shared
scorecard fields printed at the end: win rate, sample size, date
range, and the baseline comparison.

No look-ahead: at each simulated prediction, the strategy only sees
data up to and including the previous trading day.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass

import pandas as pd

from toolbox import data_loader, strategy_example

MIN_HISTORY = 50  # matches strategy_example.LONG_WINDOW


@dataclass
class ScoreCard:
    tickers: list[str]
    start_date: str
    end_date: str
    sample_size: int
    wins: int
    strategy_return_pct: float
    baseline_return_pct: float

    @property
    def win_rate(self) -> float:
        return self.wins / self.sample_size if self.sample_size else 0.0

    def print_report(self) -> None:
        print("=== Scorecard ===")
        print(f"Tickers tested: {', '.join(self.tickers)}")
        print(f"Date range: {self.start_date} to {self.end_date}")
        print(f"Sample size (number of calls): {self.sample_size}")
        if self.sample_size < 30:
            print("NOTE: sample size is below 30. Report and explain this if you submit it.")
        print(f"Win rate: {self.win_rate:.1%}")
        print(f"Strategy return over period: {self.strategy_return_pct:+.2f}%")
        print(f"Buy-and-hold baseline return over period: {self.baseline_return_pct:+.2f}%")


def _walk_forward_calls(history: pd.DataFrame, test_days: int, predict_fn) -> tuple[int, int, float]:
    """Return (wins, total, strategy_return_pct) over the last test_days trading days.

    strategy_return_pct simulates holding long on each "up" call and
    staying flat (no position) on each "down" call, compounded daily.
    """
    closes = history["Close"]
    total_rows = len(history)
    test_start_idx = max(MIN_HISTORY, total_rows - test_days - 1)

    wins = 0
    total = 0
    equity = 1.0
    for i in range(test_start_idx, total_rows - 1):
        seen_so_far = history.iloc[: i + 1]  # up to and including day i, nothing from the future
        prediction = predict_fn(seen_so_far)

        day_return = closes.iloc[i + 1] / closes.iloc[i] - 1
        actual_move = "up" if day_return > 0 else "down"
        if prediction == actual_move:
            wins += 1
        if prediction == "up":
            equity *= 1 + day_return
        total += 1

    strategy_return_pct = (equity - 1) * 100
    return wins, total, strategy_return_pct


def run(tickers: list[str], test_days: int = 21, predict_fn=strategy_example.predict) -> ScoreCard:
    total_wins = 0
    total_calls = 0
    strategy_returns = []
    baseline_returns = []
    start_dates = []
    end_dates = []

    for ticker in tickers:
        history = data_loader.load(ticker, period="1y")
        wins, calls, strategy_return = _walk_forward_calls(history, test_days, predict_fn)
        total_wins += wins
        total_calls += calls
        strategy_returns.append(strategy_return)

        test_slice = history.iloc[-test_days:]
        start_dates.append(test_slice.index.min())
        end_dates.append(test_slice.index.max())

        hold_return = (test_slice["Close"].iloc[-1] / test_slice["Close"].iloc[0] - 1) * 100
        baseline_returns.append(hold_return)

    return ScoreCard(
        tickers=tickers,
        start_date=str(min(start_dates).date()),
        end_date=str(max(end_dates).date()),
        sample_size=total_calls,
        wins=total_wins,
        strategy_return_pct=sum(strategy_returns) / len(strategy_returns),
        baseline_return_pct=sum(baseline_returns) / len(baseline_returns),
    )


if __name__ == "__main__":
    tickers = sys.argv[1:] or ["AAPL", "MSFT"]
    scorecard = run(tickers)
    scorecard.print_report()
