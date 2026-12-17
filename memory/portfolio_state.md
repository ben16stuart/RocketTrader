# Portfolio State

**Last Updated**: 2026-12-17 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,647.55 |
| Rocket's Allocated Slice (30%) | $2,894.26 |
| Cash Available (shared, pooled) | $858.13 |
| Total Invested (both agents) | $8,789.42 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **+$77 (+2.71%)** vs IWM +2.36% · daily loss cap $145: OK |
| **Rocket own book since 7/20** | **+1.48%** vs IWM -9.47% → **+10.95 pts** |
| **Rocket own book since 10/6 (new rules)** | **+4.65%** vs IWM -5.94% → **+10.58 pts** |
| **Rocket own book this week** | **+2.96%** vs IWM +0.53% → **+2.43 pts** |
| Rocket return since rebase (SHARED account, not own book) | -4.53% |
| IWM return since rebase | -8.89% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.36% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 94.4% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 5.6% | buffer only (<= 10%) |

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
| AMPL | 20 ($384) | $17.15 | $19.20 | $18.32 | $+41.00 | +12.0% |
| APPN | 6 ($338) | $56.80 | $56.40 | $55.46 | $-2.43 | -0.7% |
| ATRC | 5 ($310) | $63.68 | $61.96 | $61.97 | $-8.59 | -2.7% |
| CDNA | 4 ($359) | $86.10 | $89.66 | $87.45 | $+14.22 | +4.1% |
| CVX | 4 ($785) | $210.70 | $196.36 | $192.81 | $-57.36 | -6.8% |
| ILMN | 4 ($925) | $195.98 | $231.34 | $224.83 | $+141.44 | +18.0% |
| JNJ | 3 ($758) | $277.80 | $252.62 | $253.50 | $-75.56 | -9.1% |
| KO | 8 ($742) | $95.22 | $92.72 | $93.14 | $-19.97 | -2.6% |
| MA | 1 ($645) | $662.52 | $644.95 | $642.64 | $-17.57 | -2.7% |
| MRK | 5 ($688) | $148.46 | $137.61 | $134.27 | $-54.24 | -7.3% |
| MTW | 15 ($348) | $23.19 | $23.20 | $22.12 | $+0.15 | +0.0% |
| OPRT | 31 ($328) | $11.48 | $10.57 | $9.97 | $-28.21 | -7.9% |
| RCEL | 21 ($392) | $16.54 | $18.68 | $18.46 | $+45.05 | +13.0% |
| SPY | 0.38 ($273) | $699.01 | $718.33 | $696.15 | $+7.34 | +2.8% |
| TGT | 5 ($817) | $152.86 | $163.34 | $162.37 | $+52.40 | +6.9% |
| V | 1 ($423) | $436.51 | $423.17 | $418.96 | $-13.35 | -3.1% |
| VIA | 7 ($274) | $48.44 | $39.19 | $38.31 | $-64.78 | -19.1% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($384), APPN ($338), ATRC ($310), CDNA ($359), MTW ($348), OPRT ($328), RCEL ($392), VIA ($274)
- **Bull's positions** (9): CVX ($785), ILMN ($925), JNJ ($758), KO ($742), MA ($645), MRK ($688), SPY ($273), TGT ($817), V ($423)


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
