# Portfolio State

**Last Updated**: 2026-12-16 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,501.66 |
| Rocket's Allocated Slice (30%) | $2,850.50 |
| Cash Available (shared, pooled) | $858.13 |
| Total Invested (both agents) | $8,643.53 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **+$39 (+1.38%)** vs IWM +0.86% · daily loss cap $143: OK |
| **Rocket own book since 7/20** | **-1.13%** vs IWM -11.47% → **+10.34 pts** |
| **Rocket own book since 10/6 (new rules)** | **+1.95%** vs IWM -8.02% → **+9.97 pts** |
| **Rocket own book this week** | **+0.31%** vs IWM -1.70% → **+2.01 pts** |
| Rocket return since rebase (SHARED account, not own book) | -5.98% |
| IWM return since rebase | -10.87% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.89% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 93.2% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 6.8% | buffer only (<= 10%) |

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
| AMPL | 20 ($367) | $17.15 | $18.35 | $18.81 | $+24.00 | +7.0% |
| APPN | 6 ($332) | $56.80 | $55.41 | $54.67 | $-8.34 | -2.4% |
| ATRC | 5 ($310) | $63.68 | $61.98 | $61.24 | $-8.53 | -2.7% |
| CDNA | 4 ($351) | $86.10 | $87.68 | $81.70 | $+6.32 | +1.8% |
| CVX | 4 ($771) | $210.70 | $192.66 | $191.42 | $-72.16 | -8.6% |
| ILMN | 4 ($900) | $195.98 | $224.89 | $210.68 | $+115.64 | +14.8% |
| JNJ | 3 ($760) | $277.80 | $253.46 | $255.67 | $-73.02 | -8.8% |
| KO | 8 ($745) | $95.22 | $93.13 | $93.33 | $-16.73 | -2.2% |
| MA | 1 ($644) | $662.52 | $643.73 | $639.88 | $-18.79 | -2.8% |
| MRK | 5 ($672) | $148.46 | $134.34 | $135.94 | $-70.61 | -9.5% |
| MTW | 15 ($332) | $23.19 | $22.12 | $21.82 | $-16.05 | -4.6% |
| OPRT | 31 ($309) | $11.48 | $9.97 | $9.78 | $-46.81 | -13.2% |
| RCEL | 21 ($387) | $16.54 | $18.45 | $17.91 | $+40.01 | +11.5% |
| SPY | 0.38 ($265) | $699.01 | $697.54 | $688.57 | $-0.56 | -0.2% |
| TGT | 5 ($811) | $152.86 | $162.16 | $158.61 | $+46.50 | +6.1% |
| V | 1 ($420) | $436.51 | $419.51 | $417.06 | $-17.00 | -3.9% |
| VIA | 7 ($269) | $48.44 | $38.37 | $39.28 | $-70.49 | -20.8% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($367), APPN ($332), ATRC ($310), CDNA ($351), MTW ($332), OPRT ($309), RCEL ($387), VIA ($269)
- **Bull's positions** (9): CVX ($771), ILMN ($900), JNJ ($760), KO ($745), MA ($644), MRK ($672), SPY ($265), TGT ($811), V ($420)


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
