# Portfolio State

**Last Updated**: 2026-12-26 16:20 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,786.25 |
| Rocket's Allocated Slice (30%) | $2,935.88 |
| Cash Available (shared, pooled) | $912.56 |
| Total Invested (both agents) | $8,873.69 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **+$11 (+0.39%)** vs IWM +0.49% · daily loss cap $147: OK |
| **Rocket own book since 7/20** | **+1.52%** vs IWM -8.29% → **+9.82 pts** = market -0.38 · picks +10.20 (t +1.09, beta 1.05) |
| **Rocket own book since 10/6 (new rules)** | **+4.69%** vs IWM -4.72% → **+9.41 pts** = market -0.72 · picks +10.13 (t +1.12, beta 1.15) |
| **Rocket own book since 10/16 (rank→judge)** | **+8.48%** vs IWM -0.88% → **+9.35 pts** = market -0.15 · picks +9.50 (t +1.02, beta 1.17) |
| **Rocket own book this week** | **-0.69%** vs IWM +0.47% → **-1.16 pts** = market +0.06 · picks -1.22 (beta 1.13, last 40d) |
| Rocket return since rebase (SHARED account, not own book) | -3.16% |
| IWM return since rebase | -7.68% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.52% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 91.3% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 8.7% | buffer only (<= 10%) |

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
| AMPL | 20 ($383) | $17.15 | $19.17 | $19.17 | $+40.40 | +11.8% |
| APPN | 6 ($340) | $56.80 | $56.74 | $56.74 | $-0.36 | -0.1% |
| ATRC | 5 ($301) | $63.68 | $60.19 | $60.19 | $-17.45 | -5.5% |
| CDNA | 4 ($331) | $86.10 | $82.63 | $82.63 | $-13.88 | -4.0% |
| CVX | 4 ($839) | $210.70 | $209.73 | $209.73 | $-3.88 | -0.5% |
| EXPO | 3 ($283) | $94.78 | $94.36 | $94.36 | $-1.26 | -0.4% |
| ILMN | 4 ($931) | $195.98 | $232.75 | $232.75 | $+147.08 | +18.8% |
| JNJ | 3 ($773) | $277.80 | $257.76 | $257.76 | $-60.12 | -7.2% |
| KO | 8 ($753) | $95.22 | $94.07 | $94.07 | $-9.21 | -1.2% |
| MA | 1 ($685) | $662.52 | $685.49 | $685.49 | $+22.97 | +3.5% |
| MRK | 5 ($694) | $148.46 | $138.86 | $138.86 | $-47.99 | -6.5% |
| RCEL | 21 ($411) | $16.54 | $19.57 | $19.57 | $+63.63 | +18.3% |
| SBC | 53 ($335) | $6.55 | $6.33 | $6.33 | $-11.66 | -3.4% |
| SPY | 0.38 ($281) | $699.01 | $740.23 | $740.23 | $+15.66 | +5.9% |
| TGT | 5 ($790) | $152.86 | $157.95 | $157.95 | $+25.45 | +3.3% |
| V | 1 ($447) | $436.51 | $447.41 | $447.41 | $+10.90 | +2.5% |
| VIA | 7 ($295) | $48.44 | $42.12 | $42.12 | $-44.24 | -13.0% |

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
- **Rocket's satellites** (8): AMPL ($383), APPN ($340), ATRC ($301), CDNA ($331), EXPO ($283), RCEL ($411), SBC ($335), VIA ($295)
- **Bull's positions** (9): CVX ($839), ILMN ($931), JNJ ($773), KO ($753), MA ($685), MRK ($694), SPY ($281), TGT ($790), V ($447)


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
Market open: No
