# Portfolio State

**Last Updated**: 2026-12-19 16:20 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,731.49 |
| Rocket's Allocated Slice (30%) | $2,919.45 |
| Cash Available (shared, pooled) | $858.13 |
| Total Invested (both agents) | $8,873.36 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **+$22 (+0.74%)** vs IWM +0.71% · daily loss cap $146: OK |
| **Rocket own book since 7/20** | **+2.23%** vs IWM -8.72% → **+10.95 pts** |
| **Rocket own book since 10/6 (new rules)** | **+5.41%** vs IWM -5.16% → **+10.58 pts** |
| **Rocket own book this week** | **+3.71%** vs IWM +1.35% → **+2.36 pts** |
| Rocket return since rebase (SHARED account, not own book) | -3.70% |
| IWM return since rebase | -8.11% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.41% |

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

| Symbol | Shares | Entry Price | Price (⚠️ NOT a settled close) | Prior Settled Close | Unrealized P&L | P&L % |
|--------|--------|-------------|---------------|---------------------|----------------|-------|
| AMPL | 20 ($384) | $17.15 | $19.20 | $19.20 | $+41.00 | +12.0% |
| APPN | 6 ($329) | $56.80 | $54.81 | $54.81 | $-11.94 | -3.5% |
| ATRC | 5 ($315) | $63.68 | $63.09 | $63.09 | $-2.95 | -0.9% |
| CDNA | 4 ($352) | $86.10 | $88.10 | $88.10 | $+8.00 | +2.3% |
| CVX | 4 ($802) | $210.70 | $200.57 | $200.57 | $-40.52 | -4.8% |
| ILMN | 4 ($934) | $195.98 | $233.47 | $233.47 | $+149.96 | +19.1% |
| JNJ | 3 ($762) | $277.80 | $254.11 | $254.11 | $-71.07 | -8.5% |
| KO | 8 ($747) | $95.22 | $93.38 | $93.38 | $-14.73 | -1.9% |
| MA | 1 ($655) | $662.52 | $654.80 | $654.80 | $-7.72 | -1.2% |
| MRK | 5 ($680) | $148.46 | $136.02 | $136.02 | $-62.19 | -8.4% |
| MTW | 15 ($355) | $23.19 | $23.64 | $23.64 | $+6.75 | +1.9% |
| OPRT | 31 ($332) | $11.48 | $10.71 | $10.71 | $-23.87 | -6.7% |
| RCEL | 21 ($393) | $16.54 | $18.72 | $18.72 | $+45.78 | +13.2% |
| SPY | 0.38 ($276) | $699.01 | $727.39 | $727.39 | $+10.79 | +4.1% |
| TGT | 5 ($834) | $152.86 | $166.83 | $166.83 | $+69.85 | +9.1% |
| V | 1 ($428) | $436.51 | $428.21 | $428.21 | $-8.30 | -1.9% |
| VIA | 7 ($294) | $48.44 | $41.96 | $41.96 | $-45.36 | -13.4% |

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
- **Rocket's satellites** (8): AMPL ($384), APPN ($329), ATRC ($315), CDNA ($352), MTW ($355), OPRT ($332), RCEL ($393), VIA ($294)
- **Bull's positions** (9): CVX ($802), ILMN ($934), JNJ ($762), KO ($747), MA ($655), MRK ($680), SPY ($276), TGT ($834), V ($428)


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
Market open: No
