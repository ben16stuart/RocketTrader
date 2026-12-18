# Portfolio State

**Last Updated**: 2026-12-18 17:15 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,794.20 |
| Rocket's Allocated Slice (30%) | $2,938.26 |
| Cash Available (shared, pooled) | $858.13 |
| Total Invested (both agents) | $8,936.07 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **+$49 (+1.70%)** vs IWM +1.16% · daily loss cap $147: OK |
| **Rocket own book since 7/20** | **+3.20%** vs IWM -8.32% → **+11.52 pts** |
| **Rocket own book since 10/6 (new rules)** | **+6.42%** vs IWM -4.75% → **+11.16 pts** |
| **Rocket own book this week** | **+4.70%** vs IWM +1.80% → **+2.90 pts** |
| Rocket return since rebase (SHARED account, not own book) | -3.08% |
| IWM return since rebase | -7.71% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.63% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 94.7% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 5.3% | buffer only (<= 10%) |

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
| AMPL | 20 ($380) | $17.15 | $19.00 | $19.21 | $+36.90 | +10.8% |
| APPN | 6 ($341) | $56.80 | $56.88 | $56.49 | $+0.48 | +0.1% |
| ATRC | 5 ($315) | $63.68 | $63.03 | $61.88 | $-3.25 | -1.0% |
| CDNA | 4 ($359) | $86.10 | $89.64 | $89.52 | $+14.14 | +4.1% |
| CVX | 4 ($801) | $210.70 | $200.29 | $196.74 | $-41.64 | -4.9% |
| ILMN | 4 ($947) | $195.98 | $236.67 | $231.32 | $+162.76 | +20.8% |
| JNJ | 3 ($763) | $277.80 | $254.17 | $252.92 | $-70.89 | -8.5% |
| KO | 8 ($752) | $95.22 | $93.97 | $92.79 | $-9.97 | -1.3% |
| MA | 1 ($660) | $662.52 | $659.61 | $645.77 | $-2.92 | -0.4% |
| MRK | 5 ($686) | $148.46 | $137.25 | $137.89 | $-56.02 | -7.5% |
| MTW | 15 ($354) | $23.19 | $23.57 | $23.18 | $+5.70 | +1.6% |
| OPRT | 31 ($344) | $11.48 | $11.11 | $10.56 | $-11.47 | -3.2% |
| RCEL | 21 ($401) | $16.54 | $19.08 | $18.68 | $+53.34 | +15.4% |
| SPY | 0.38 ($277) | $699.01 | $727.82 | $719.14 | $+10.95 | +4.1% |
| TGT | 5 ($838) | $152.86 | $167.59 | $163.19 | $+73.67 | +9.6% |
| V | 1 ($431) | $436.51 | $431.03 | $423.64 | $-5.48 | -1.3% |
| VIA | 7 ($289) | $48.44 | $41.28 | $39.22 | $-50.12 | -14.8% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($380), APPN ($341), ATRC ($315), CDNA ($359), MTW ($354), OPRT ($344), RCEL ($401), VIA ($289)
- **Bull's positions** (9): CVX ($801), ILMN ($947), JNJ ($763), KO ($752), MA ($660), MRK ($686), SPY ($277), TGT ($838), V ($431)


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
