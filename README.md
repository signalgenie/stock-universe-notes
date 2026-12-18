# Stock Universe & Tier Notes

A running record of a quantitative stock-screening exercise on NSE-listed
equities: which stocks are tracked, which tier they sit in, and the
reasoning behind each tier assignment. Pure research notes — no
recommendations, no advice.

## Methodology

Each candidate is evaluated with a 10-year historical backtest against a
fixed, repeatable scoring and exit methodology, using the same framework
across every stock so results are comparable. Key checks:

- **Win rate** — percentage of historical trades that closed positive.
- **Average / worst return per trade** — size of typical and tail outcomes.
- **Trade count** — enough history to trust the win rate (very low counts
  are treated with caution regardless of how clean they look).
- **Liquidity** — average daily traded value; thin names are excluded
  even with a clean backtest, since real entries/exits need volume.
- **"Grinder" check** — the sharpest filter. A clean backtest can be a
  stale artifact of a decline that hasn't reversed: a stock can show a
  100% historical win rate purely because every winning trade happened
  *before* a still-unrecovered crash. This is checked by tracking how
  close the price has come to its all-time high across multiple trailing
  windows (3/6/9/12/18/24 months) — a monotonically *worsening* sequence
  (e.g. 92%→90%→86%→82%→78%→66% of ATH as the window narrows toward now)
  flags a stock as still declining, even if the raw backtest numbers look
  fine standalone.

## Tiers

| Tier | Meaning |
|---|---|
| **Active — Full Rotation** | Passes all checks; eligible for new entries under every applicable strategy. |
| **Restricted — Tracking Only** | Historically clean backtest, but recovery toward the prior all-time high has stalled or reversed. Kept for monitoring only — not eligible for new entries. |
| **Restricted — Oversold-Recovery Only** | Same underlying concern as tracking-only, but still clears a narrower oversold-recovery-specific screen. |
| **Research Candidate** | Passed the backtest bar (win rate ≥70%, no catastrophic single trade) but hasn't yet been promoted to the active tier. |
| **Rejected** | Failed one or more checks. See category breakdown below — individual reasoning logs are internal and not published here; only the category and count are shown. |

## Files (`/data`)

**Easiest way to read it:** open [`data/stock_universe.xlsx`](data/stock_universe.xlsx) in Excel or Google Sheets. One sheet per JSON file below, with filters and frozen headers. The JSON files remain the source for anyone using the data in code. The workbook is rebuilt automatically when the JSON changes (`scripts/build_excel.py`, run by a GitHub Action).

| File | Contents |
|---|---|
| `active.json` | Stocks eligible for new entries. |
| `restricted_tracking.json` | Tracking-only, with the generic reason. |
| `restricted_value_only.json` | Oversold-recovery-only eligible. |
| `research_candidates.json` | Candidates with full backtest parameters (win rate, avg/worst return, trade count, liquidity, market cap). |
| `rejected_summary.json` | Rejection categories with counts and a generic explanation of each. |
| `rejected_examples.json` | A handful of named symbols per rejection category, for reference — category and date only. |

## Rejection categories

| Category | What it means |
|---|---|
| `grinder` | Clean historical win rate, but no real recovery toward the all-time high — likely a stale pre-crash backtest, not a repeatable setup. |
| `liquidity` / `low_liquidity` | Daily traded value too thin for reliable execution. |
| `low_trade_count` | Too few historical trades (10yr backtest) to trust the numbers. |
| `low_win_rate` | Below the minimum win-rate bar. |
| `negative_expectancy` | Average return per trade is negative/near-zero. |
| `resilience_slow_recovery` | Under watch — recovery has stalled recently; not an outright reject. |
| `sme_ineligible` | SME-board listing, excluded by eligibility rules. |
| `sector_policy` | Excluded at a sector level rather than per-stock. |
| `fundamental_redflag` | A governance/audit/promoter/insolvency-related flag surfaced during review. |
| `unknown_stat_filter` | Filtered on a statistical check whose specific reason wasn't preserved. |

## Scope and disclaimer

This is a research/screening log, not investment advice, a recommendation,
or an offer to buy/sell any security. Figures are historical backtest
statistics only and do not guarantee future results. Not SEBI registered.
Do your own research.
