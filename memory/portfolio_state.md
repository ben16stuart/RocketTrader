# Portfolio State

**Last Updated**: 2026-12-17 17:15 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,610.11 |
| Rocket's Allocated Slice (30%) | $2,883.03 |
| Cash Available (shared, pooled) | $858.13 |
| Total Invested (both agents) | $8,751.98 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **+$58 (+2.03%)** vs IWM +2.05% · daily loss cap $144: OK |
| **Rocket own book since 7/20** | **+0.81%** vs IWM -9.74% → **+10.55 pts** |
| **Rocket own book since 10/6 (new rules)** | **+3.95%** vs IWM -6.22% → **+10.17 pts** |
| **Rocket own book this week** | **+2.27%** vs IWM +0.22% → **+2.05 pts** |
| Rocket return since rebase (SHARED account, not own book) | -4.90% |
| IWM return since rebase | -9.13% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.23% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 94.1% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 5.9% | buffer only (<= 10%) |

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
| AMPL | 20 ($370) | $17.15 | $18.51 | $18.32 | $+27.20 | +7.9% |
| APPN | 6 ($335) | $56.80 | $55.84 | $55.46 | $-5.76 | -1.7% |
| ATRC | 5 ($313) | $63.68 | $62.51 | $61.97 | $-5.88 | -1.8% |
| CDNA | 4 ($359) | $86.10 | $89.76 | $87.45 | $+14.64 | +4.3% |
| CVX | 4 ($786) | $210.70 | $196.53 | $192.81 | $-56.68 | -6.7% |
| ILMN | 4 ($923) | $195.98 | $230.69 | $224.83 | $+138.84 | +17.7% |
| JNJ | 3 ($753) | $277.80 | $251.15 | $253.50 | $-79.95 | -9.6% |
| KO | 8 ($741) | $95.22 | $92.68 | $93.14 | $-20.33 | -2.7% |
| MA | 1 ($644) | $662.52 | $643.55 | $642.64 | $-18.97 | -2.9% |
| MRK | 5 ($687) | $148.46 | $137.49 | $134.27 | $-54.84 | -7.4% |
| MTW | 15 ($343) | $23.19 | $22.85 | $22.12 | $-5.10 | -1.5% |
| OPRT | 31 ($317) | $11.48 | $10.24 | $9.97 | $-38.44 | -10.8% |
| RCEL | 21 ($402) | $16.54 | $19.13 | $18.46 | $+54.39 | +15.7% |
| SPY | 0.38 ($272) | $699.01 | $714.96 | $696.15 | $+6.06 | +2.3% |
| TGT | 5 ($810) | $152.86 | $162.07 | $162.37 | $+46.05 | +6.0% |
| V | 1 ($422) | $436.51 | $421.75 | $418.96 | $-14.76 | -3.4% |
| VIA | 7 ($275) | $48.44 | $39.24 | $38.31 | $-64.40 | -19.0% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($370), APPN ($335), ATRC ($313), CDNA ($359), MTW ($343), OPRT ($317), RCEL ($402), VIA ($275)
- **Bull's positions** (9): CVX ($786), ILMN ($923), JNJ ($753), KO ($741), MA ($644), MRK ($687), SPY ($272), TGT ($810), V ($422)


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
