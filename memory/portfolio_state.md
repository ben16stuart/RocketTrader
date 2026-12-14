# Portfolio State

**Last Updated**: 2026-12-14 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,513.91 |
| Rocket's Allocated Slice (30%) | $2,854.17 |
| Cash Available (shared, pooled) | $858.17 |
| Total Invested (both agents) | $8,655.74 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **+$20 (+0.71%)** vs IWM -0.71% · daily loss cap $143: OK |
| **Rocket own book since 7/20** | **-0.73%** vs IWM -10.58% → **+9.85 pts** |
| **Rocket own book since 10/6 (new rules)** | **+2.37%** vs IWM -7.09% → **+9.46 pts** |
| **Rocket own book this week** | **+0.71%** vs IWM -0.71% → **+1.42 pts** |
| Rocket return since rebase (SHARED account, not own book) | -5.86% |
| IWM return since rebase | -10.32% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.46% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 93.5% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 6.5% | buffer only (<= 10%) |

✅ **Satellite floor met.**

**Rebase Date**: 2026-07-20 (account merged with Bull — prior standalone
history since 2026-04-20 is preserved in memory/weekly_reviews/)

⚠️ **Cash and buying power above are POOLED with Bull.** Before sizing any
trade, check actual available cash — do not assume the full allocated slice
is available if Bull has open positions consuming shared cash.

---

## Open Positions (shared account — yours AND Bull's)

Ownership is reconciled below — do not re-derive it from the trade log.

| Symbol | Shares | Entry Price | Price (LIVE, session open) | Prior Settled Close | Unrealized P&L | P&L % |
|--------|--------|-------------|---------------|---------------------|----------------|-------|
| AMPL | 20 ($370) | $17.15 | $18.49 | $18.48 | $+26.80 | +7.8% |
| APPN | 6 ($334) | $56.80 | $55.75 | $55.09 | $-6.30 | -1.8% |
| ATRC | 5 ($301) | $63.68 | $60.21 | $59.17 | $-17.35 | -5.4% |
| CDNA | 4 ($331) | $86.10 | $82.85 | $81.17 | $-13.00 | -3.8% |
| CVX | 4 ($790) | $210.70 | $197.43 | $198.47 | $-53.08 | -6.3% |
| ILMN | 4 ($804) | $195.98 | $200.99 | $198.65 | $+20.04 | +2.6% |
| JNJ | 3 ($781) | $277.80 | $260.32 | $258.48 | $-52.44 | -6.3% |
| KO | 8 ($748) | $95.22 | $93.47 | $94.18 | $-14.01 | -1.8% |
| MA | 1 ($657) | $662.52 | $657.35 | $661.33 | $-5.17 | -0.8% |
| MRK | 5 ($697) | $148.46 | $139.36 | $139.17 | $-45.49 | -6.1% |
| MTW | 15 ($327) | $23.19 | $21.83 | $22.92 | $-20.40 | -5.9% |
| OPRT | 31 ($323) | $11.48 | $10.43 | $10.52 | $-32.55 | -9.1% |
| RCEL | 21 ($387) | $16.54 | $18.45 | $17.07 | $+40.11 | +11.5% |
| SPY | 0.38 ($265) | $699.01 | $698.43 | $705.29 | $-0.22 | -0.1% |
| TGT | 5 ($815) | $152.86 | $163.05 | $164.30 | $+50.95 | +6.7% |
| V | 1 ($429) | $436.51 | $429.13 | $429.40 | $-7.38 | -1.7% |
| VIA | 7 ($294) | $48.44 | $42.02 | $40.90 | $-44.96 | -13.3% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($370), APPN ($334), ATRC ($301), CDNA ($331), MTW ($327), OPRT ($323), RCEL ($387), VIA ($294)
- **Bull's positions** (9): CVX ($790), ILMN ($804), JNJ ($781), KO ($748), MA ($657), MRK ($697), SPY ($265), TGT ($815), V ($429)


---

## Open Orders

| Order ID | Symbol | Side | Qty | Type | Status |
|----------|--------|------|-----|------|--------|
| dcbe4dbd… | MTW | sell | 15 | trailing_stop | new |
| 81af57ee… | APPN | sell | 6 | trailing_stop | new |
| 4e91a8da… | MA | sell | 1 | trailing_stop | new |
| 98a878e7… | OPRT | sell | 31 | trailing_stop | new |
| e9969ece… | ATRC | sell | 5 | trailing_stop | new |
| 5252342b… | RCEL | sell | 21 | trailing_stop | new |
| 1149ce66… | V | sell | 1 | trailing_stop | new |
| cd469620… | VIA | sell | 7 | trailing_stop | new |
| a2ae8b6b… | ILMN | sell | 4 | trailing_stop | new |
| 28312c92… | KO | sell | 8 | trailing_stop | new |
| 9bc10b9b… | AMPL | sell | 20 | trailing_stop | new |
| bc4c3fd4… | CVX | sell | 4 | trailing_stop | new |
| dea7e594… | JNJ | sell | 3 | trailing_stop | new |
| 2eba575a… | CDNA | sell | 4 | trailing_stop | new |
| db547488… | MRK | sell | 5 | trailing_stop | new |
| 4df6cc1d… | TGT | sell | 5 | trailing_stop | new |

---

## Weekly Trade Count

Trades placed this week: 2 / 5 max
Market open: Yes
