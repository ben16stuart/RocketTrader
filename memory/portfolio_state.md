# Portfolio State

**Last Updated**: 2026-12-21 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,745.40 |
| Rocket's Allocated Slice (30%) | $2,923.62 |
| Cash Available (shared, pooled) | $912.59 |
| Total Invested (both agents) | $8,832.81 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **+$15 (+0.50%)** vs IWM +0.29% · daily loss cap $146: OK |
| **Rocket own book since 7/20** | **+2.74%** vs IWM -8.46% → **+11.19 pts** = market -0.44 · picks +11.63 (t +1.24, beta 1.05) |
| **Rocket own book since 10/6 (new rules)** | **+5.94%** vs IWM -4.89% → **+10.83 pts** = market -0.79 · picks +11.62 (t +1.29, beta 1.16) |
| **Rocket own book since 10/16 (rank→judge)** | **+9.77%** vs IWM -1.05% → **+10.83 pts** = market -0.19 · picks +11.02 (t +1.19, beta 1.18) |
| **Rocket own book this week** | **+0.50%** vs IWM +0.29% → **+0.21 pts** = market +0.06 · picks +0.15 (beta 1.19, last 40d) |
| Rocket return since rebase (SHARED account, not own book) | -3.57% |
| IWM return since rebase | -7.85% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.28% |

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

| Symbol | Shares | Entry Price | Price (LIVE, session open) | Prior Settled Close | Unrealized P&L | P&L % |
|--------|--------|-------------|---------------|---------------------|----------------|-------|
| AMPL | 20 ($387) | $17.15 | $19.37 | $19.20 | $+44.40 | +12.9% |
| APPN | 6 ($327) | $56.80 | $54.47 | $54.81 | $-14.01 | -4.1% |
| ATRC | 5 ($312) | $63.68 | $62.38 | $63.09 | $-6.51 | -2.0% |
| CDNA | 4 ($372) | $86.10 | $92.93 | $88.10 | $+27.32 | +7.9% |
| CVX | 4 ($816) | $210.70 | $203.96 | $200.57 | $-26.96 | -3.2% |
| EXPO | 3 ($280) | $94.78 | $93.20 | $94.04 | $-4.74 | -1.7% |
| ILMN | 4 ($952) | $195.98 | $237.90 | $233.47 | $+167.68 | +21.4% |
| JNJ | 3 ($763) | $277.80 | $254.28 | $254.11 | $-70.56 | -8.5% |
| KO | 8 ($742) | $95.22 | $92.77 | $93.38 | $-19.61 | -2.6% |
| MA | 1 ($659) | $662.52 | $658.78 | $654.80 | $-3.74 | -0.6% |
| MRK | 5 ($680) | $148.46 | $136.06 | $136.02 | $-62.02 | -8.4% |
| RCEL | 21 ($399) | $16.54 | $19.00 | $18.72 | $+51.66 | +14.9% |
| SBC | 53 ($343) | $6.55 | $6.46 | $6.46 | $-4.50 | -1.3% |
| SPY | 0.38 ($278) | $699.01 | $731.91 | $727.39 | $+12.50 | +4.7% |
| TGT | 5 ($797) | $152.86 | $159.31 | $166.83 | $+32.25 | +4.2% |
| V | 1 ($433) | $436.51 | $432.88 | $428.21 | $-3.63 | -0.8% |
| VIA | 7 ($295) | $48.44 | $42.10 | $41.96 | $-44.34 | -13.1% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($387), APPN ($327), ATRC ($312), CDNA ($372), EXPO ($280), RCEL ($399), SBC ($343), VIA ($295)
- **Bull's positions** (9): CVX ($816), ILMN ($952), JNJ ($763), KO ($742), MA ($659), MRK ($680), SPY ($278), TGT ($797), V ($433)


---

## Open Orders

| Order ID | Symbol | Side | Qty | Type | Status |
|----------|--------|------|-----|------|--------|
| 8a153e79… | SBC | sell | 53 | trailing_stop | new |
| 8eb2e5f0… | EXPO | sell | 3 | trailing_stop | new |
| 81af57ee… | APPN | sell | 6 | trailing_stop | new |
| 4e91a8da… | MA | sell | 1 | trailing_stop | new |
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
