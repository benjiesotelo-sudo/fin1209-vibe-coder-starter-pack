# Repository rubric (out of 100)

This project is the second exam for the course and counts 25% of the course grade. The repository and the video are each half of the project grade. These weights are suggested starting points and may be adjusted before grading.

Grading favors honest, careful measurement over a high profit number. One month of profit is mostly luck.

| Criterion | Points |
|---|---|
| Honest test (backtest rigor) | 20 |
| Originality and ambition | 15 |
| Strategy grounding | 15 |
| Results (prediction quality) | 15 |
| Working program and code quality | 10 |
| Pull request discipline | 10 |
| Work division evidence | 10 |
| Documentation | 5 |

## Honest test (backtest rigor), 20 points

- Excellent (17-20): no look-ahead leakage, correct trading-day handling, a real train/test or walk-forward split, a naive baseline reported, sample size at or above 30 with dates printed, or a smaller sample size with a clear explanation.
- Good (12-16): mostly correct, one minor gap (for example sample size below 30 without explanation, or baseline present but not clearly compared).
- Weak (6-11): a real backtest exists but has a meaningful flaw, for example partial look-ahead leakage or no walk-forward structure.
- Missing or invalid (0-5): no real backtest, or the test is invalidated by leakage.

## Originality and ambition, 15 points

- Excellent (12-15): a clearly thought-through idea, not a copy of the sample rule, with a scope the team actually finished.
- Good (8-11): a reasonable, somewhat generic idea, finished.
- Weak (4-7): a thin or barely-changed idea.
- Missing (0-3): the sample strategy submitted unchanged, or no real idea present.

## Strategy grounding, 15 points

- Excellent (12-15): every rule is written down with rationale, source, and parameters, including rules the team invented themselves.
- Good (8-11): rules are documented but thin on rationale or source for one or more rules.
- Weak (4-7): rules exist in code but are not documented, or documentation does not match the code.
- Missing (0-3): no documented rules.

## Results (prediction quality), 15 points

- Excellent (12-15): results are reported honestly with full context (sample size, dates, baseline), whatever the actual number turned out to be.
- Good (8-11): results reported but missing some context (for example no baseline comparison shown alongside the number).
- Weak (4-7): results reported selectively or without enough context to judge them.
- Missing (0-3): no results reported, or results presented without the backtest behind them.

## Working program and code quality, 10 points

- Excellent (8-10): the program runs end to end, reasonably organized, reasonably tested.
- Good (6-7): runs with minor rough edges.
- Weak (3-5): runs only partially or with real friction.
- Missing (0-2): does not run.

## Pull request discipline, 10 points

- Excellent (8-10): branch protection in place, every merge went through a reviewed pull request, clear branch naming and commit messages.
- Good (6-7): mostly followed, a small number of exceptions.
- Weak (3-5): pull requests used inconsistently, direct pushes to `main` happened.
- Missing (0-2): no real pull request workflow.

## Work division evidence, 10 points

- Excellent (8-10): `ROLES.md` matches commit and pull request history, every member visibly contributed.
- Good (6-7): roles mostly match, one member's contribution is thin.
- Weak (3-5): uneven contribution, one or more members barely present in history.
- Missing (0-2): no evidence of divided work.

## Documentation, 5 points

- Excellent (4-5): README, strategy card, and results file are clear, accurate, and brief.
- Good (3): present and mostly accurate.
- Weak (1-2): thin or out of date.
- Missing (0): absent.
