# Portfolio State

**Last Updated**: 2026-12-12 16:20 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,495.93 |
| Rocket's Allocated Slice (30%) | $2,848.78 |
| Cash Available (shared, pooled) | $1,024.97 |
| Total Invested (both agents) | $8,470.96 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **-$8 (-0.27%)** vs IWM -0.33% · daily loss cap $142: OK |
| **Rocket own book since 7/20** | **-1.43%** vs IWM -9.94% → **+8.51 pts** |
| **Rocket own book since 10/6 (new rules)** | **+1.64%** vs IWM -6.43% → **+8.07 pts** |
| **Rocket own book this week** | **-5.40%** vs IWM -4.55% → **-0.85 pts** |
| Rocket return since rebase (SHARED account, not own book) | -6.03% |
| IWM return since rebase | -9.71% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +3.68% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 92.8% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 7.2% | buffer only (<= 10%) |

✅ **Satellite floor met.**

**Rebase Date**: 2026-07-20 (account merged with Bull — prior standalone
history since 2026-04-20 is preserved in memory/weekly_reviews/)

⚠️ **Cash and buying power above are POOLED with Bull.** Before sizing any
trade, check actual available cash — do not assume the full allocated slice
is available if Bull has open positions consuming shared cash.

---

## Open Positions (shared account — yours AND Bull's)

Ownership is reconciled below — do not re-derive it from the trade log.

| Symbol | Shares | Entry Price | Price (⚠️ NOT a settled close) | Prior Settled Close | Unrealized P&L | P&L % |
|--------|--------|-------------|---------------|---------------------|----------------|-------|
| AMPL | 20 ($370) | $17.15 | $18.48 | $18.48 | $+26.60 | +7.8% |
| ATRC | 5 ($296) | $63.68 | $59.17 | $59.17 | $-22.55 | -7.1% |
| CBRL | 5 ($338) | $67.16 | $67.65 | $67.65 | $+2.45 | +0.7% |
| CDNA | 4 ($325) | $86.10 | $81.17 | $81.17 | $-19.72 | -5.7% |
| CVX | 4 ($794) | $210.70 | $198.47 | $198.47 | $-48.92 | -5.8% |
| ELF | 3 ($345) | $111.06 | $114.96 | $114.96 | $+11.70 | +3.5% |
| ILMN | 4 ($795) | $195.98 | $198.65 | $198.65 | $+10.68 | +1.4% |
| JNJ | 3 ($775) | $277.80 | $258.48 | $258.48 | $-57.96 | -7.0% |
| KO | 8 ($753) | $95.22 | $94.18 | $94.18 | $-8.33 | -1.1% |
| MRK | 5 ($696) | $148.46 | $139.17 | $139.17 | $-46.44 | -6.3% |
| OPRT | 31 ($326) | $11.48 | $10.52 | $10.52 | $-29.76 | -8.4% |
| RCEL | 21 ($358) | $16.54 | $17.07 | $17.07 | $+11.13 | +3.2% |
| TGT | 5 ($822) | $152.86 | $164.30 | $164.30 | $+57.20 | +7.5% |
| V | 1 ($429) | $436.51 | $429.40 | $429.40 | $-7.11 | -1.6% |
| VIA | 7 ($286) | $48.44 | $40.90 | $40.90 | $-52.78 | -15.6% |
| XOM | 5 ($763) | $164.24 | $152.54 | $152.54 | $-58.50 | -7.1% |

⚠️ **The market is CLOSED. The price column is the last trade, which outside
regular hours can be a single thin pre/post-market print — it is NOT a settled
close and must never be recorded as one, quoted as a session move, or used to
decide whether a trailing stop has fired.** Alpaca trailing stops evaluate on
regular-hours trades only. Use the **Prior Settled Close** column for anything
written into memory; re-read live at `market_open`.

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($370), ATRC ($296), CBRL ($338), CDNA ($325), ELF ($345), OPRT ($326), RCEL ($358), VIA ($286)
- **Bull's positions** (8): CVX ($794), ILMN ($795), JNJ ($775), KO ($753), MRK ($696), TGT ($822), V ($429), XOM ($763)


---

## Open Orders

| Order ID | Symbol | Side | Qty | Type | Status |
|----------|--------|------|-----|------|--------|
| 98a878e7… | OPRT | sell | 31 | trailing_stop | new |
| e9969ece… | ATRC | sell | 5 | trailing_stop | new |
| 5252342b… | RCEL | sell | 21 | trailing_stop | new |
| 1149ce66… | V | sell | 1 | trailing_stop | new |
| 3e7d5900… | ELF | sell | 3 | trailing_stop | new |
| cd469620… | VIA | sell | 7 | trailing_stop | new |
| a2ae8b6b… | ILMN | sell | 4 | trailing_stop | new |
| 28312c92… | KO | sell | 8 | trailing_stop | new |
| 39ae6bab… | CBRL | sell | 5 | trailing_stop | new |
| 9bc10b9b… | AMPL | sell | 20 | trailing_stop | new |
| 402787f0… | XOM | sell | 5 | trailing_stop | new |
| bc4c3fd4… | CVX | sell | 4 | trailing_stop | new |
| dea7e594… | JNJ | sell | 3 | trailing_stop | new |
| 2eba575a… | CDNA | sell | 4 | trailing_stop | new |
| db547488… | MRK | sell | 5 | trailing_stop | new |
| 4df6cc1d… | TGT | sell | 5 | trailing_stop | new |

---

## Weekly Trade Count

Trades placed this week: 3 / 5 max
Market open: No
