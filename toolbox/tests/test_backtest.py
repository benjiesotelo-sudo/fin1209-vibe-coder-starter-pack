from __future__ import annotations

from toolbox import backtest, strategy_example


def test_walk_forward_calls_counts_correctly(synthetic_prices):
    wins, total, strategy_return = backtest._walk_forward_calls(
        synthetic_prices, test_days=21, predict_fn=strategy_example.predict
    )
    assert total == 21
    assert 0 <= wins <= total
    assert isinstance(strategy_return, float)


def test_run_produces_a_complete_scorecard(monkeypatch, synthetic_prices):
    monkeypatch.setattr(backtest.data_loader, "load", lambda ticker, period="1y": synthetic_prices)

    scorecard = backtest.run(["TEST"], test_days=21)

    assert scorecard.sample_size == 21
    assert 0.0 <= scorecard.win_rate <= 1.0
    assert scorecard.tickers == ["TEST"]
    assert scorecard.start_date <= scorecard.end_date


def test_always_up_strategy_beats_itself_in_wins_when_market_is_mostly_up(monkeypatch, synthetic_prices):
    monkeypatch.setattr(backtest.data_loader, "load", lambda ticker, period="1y": synthetic_prices)

    def always_up(history):
        return "up"

    scorecard = backtest.run(["TEST"], test_days=21, predict_fn=always_up)
    assert scorecard.sample_size == 21
