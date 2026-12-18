# Portfolio State

**Last Updated**: 2026-12-18 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,729.27 |
| Rocket's Allocated Slice (30%) | $2,918.78 |
| Cash Available (shared, pooled) | $858.13 |
| Total Invested (both agents) | $8,871.14 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **+$19 (+0.65%)** vs IWM +0.63% · daily loss cap $146: OK |
| **Rocket own book since 7/20** | **+2.13%** vs IWM -8.80% → **+10.93 pts** |
| **Rocket own book since 10/6 (new rules)** | **+5.32%** vs IWM -5.24% → **+10.56 pts** |
| **Rocket own book this week** | **+3.62%** vs IWM +1.27% → **+2.35 pts** |
| Rocket return since rebase (SHARED account, not own book) | -3.73% |
| IWM return since rebase | -8.20% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.47% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 94.3% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 5.7% | buffer only (<= 10%) |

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
| AMPL | 20 ($385) | $17.15 | $19.25 | $19.21 | $+41.90 | +12.2% |
| APPN | 6 ($329) | $56.80 | $54.76 | $56.49 | $-12.24 | -3.6% |
| ATRC | 5 ($315) | $63.68 | $63.08 | $61.88 | $-3.00 | -0.9% |
| CDNA | 4 ($353) | $86.10 | $88.15 | $89.52 | $+8.20 | +2.4% |
| CVX | 4 ($803) | $210.70 | $200.72 | $196.74 | $-39.94 | -4.7% |
| ILMN | 4 ($934) | $195.98 | $233.50 | $231.32 | $+150.08 | +19.1% |
| JNJ | 3 ($762) | $277.80 | $254.12 | $252.92 | $-71.03 | -8.5% |
| KO | 8 ($746) | $95.22 | $93.26 | $92.79 | $-15.69 | -2.1% |
| MA | 1 ($655) | $662.52 | $654.97 | $645.77 | $-7.55 | -1.1% |
| MRK | 5 ($681) | $148.46 | $136.20 | $137.89 | $-61.29 | -8.3% |
| MTW | 15 ($352) | $23.19 | $23.49 | $23.18 | $+4.50 | +1.3% |
| OPRT | 31 ($331) | $11.48 | $10.68 | $10.56 | $-24.95 | -7.0% |
| RCEL | 21 ($393) | $16.54 | $18.71 | $18.68 | $+45.57 | +13.1% |
| SPY | 0.38 ($276) | $699.01 | $726.45 | $719.14 | $+10.43 | +3.9% |
| TGT | 5 ($833) | $152.86 | $166.60 | $163.19 | $+68.70 | +9.0% |
| V | 1 ($428) | $436.51 | $428.14 | $423.64 | $-8.37 | -1.9% |
| VIA | 7 ($295) | $48.44 | $42.13 | $39.22 | $-44.17 | -13.0% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($385), APPN ($329), ATRC ($315), CDNA ($353), MTW ($352), OPRT ($331), RCEL ($393), VIA ($295)
- **Bull's positions** (9): CVX ($803), ILMN ($934), JNJ ($762), KO ($746), MA ($655), MRK ($681), SPY ($276), TGT ($833), V ($428)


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
