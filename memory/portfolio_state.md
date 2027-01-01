# Portfolio State

**Last Updated**: 2027-01-01 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,773.38 |
| Rocket's Allocated Slice (30%) | $2,932.01 |
| Cash Available (shared, pooled) | $1,135.26 |
| Total Invested (both agents) | $8,638.12 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **-$0 (-0.00%)** vs IWM -0.00% · daily loss cap $147: OK |
| **Rocket own book since 7/20** | **+0.60%** vs IWM -11.07% → **+11.67 pts** = market -0.36 · picks +12.03 (t +1.28, beta 1.03) |
| **Rocket own book since 10/6 (new rules)** | **+3.73%** vs IWM -7.61% → **+11.34 pts** = market -1.02 · picks +12.36 (t +1.35, beta 1.13) |
| **Rocket own book since 10/16 (rank→judge)** | **+7.49%** vs IWM -3.88% → **+11.37 pts** = market -0.58 · picks +11.95 (t +1.27, beta 1.15) |
| **Rocket own book this week** | **-0.91%** vs IWM -3.03% → **+2.12 pts** = market -0.27 · picks +2.39 (beta 1.09, last 40d) |
| Rocket return since rebase (SHARED account, not own book) | -3.29% |
| IWM return since rebase | -10.48% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +7.19% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 86.4% | must be >= 50.0% |
| Core (IWM) | 3.9% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 9.7% | buffer only (<= 10%) |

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
| AMPL | 20 ($390) | $17.15 | $19.51 | $19.51 | $+47.20 | +13.8% |
| ANF | 1 ($185) | $193.58 | $185.14 | $185.14 | $-8.44 | -4.4% |
| APPN | 6 ($349) | $56.80 | $58.13 | $58.13 | $+7.98 | +2.3% |
| ATRC | 5 ($295) | $63.68 | $59.03 | $59.03 | $-23.25 | -7.3% |
| CDNA | 4 ($322) | $86.10 | $80.40 | $80.40 | $-22.80 | -6.6% |
| CVX | 4 ($863) | $210.70 | $215.87 | $215.87 | $+20.68 | +2.5% |
| EXPO | 3 ($275) | $94.78 | $91.72 | $91.72 | $-9.18 | -3.2% |
| IWM | 0.4368 ($114) | $267.18 | $259.94 | $259.94 | $-3.16 | -2.7% |
| JNJ | 3 ($771) | $277.80 | $257.09 | $257.09 | $-62.13 | -7.5% |
| KO | 8 ($746) | $95.22 | $93.24 | $93.24 | $-15.85 | -2.1% |
| MA | 1 ($664) | $662.52 | $663.60 | $663.60 | $+1.08 | +0.2% |
| MRK | 5 ($687) | $148.46 | $137.39 | $137.39 | $-55.34 | -7.5% |
| MRNA | 3 ($765) | $234.58 | $255.01 | $255.01 | $+61.30 | +8.7% |
| RCEL | 21 ($420) | $16.54 | $20.02 | $20.02 | $+73.08 | +21.0% |
| SPY | 0.38 ($275) | $699.01 | $723.41 | $723.41 | $+9.27 | +3.5% |
| TGT | 5 ($785) | $152.86 | $156.95 | $156.95 | $+20.45 | +2.7% |
| V | 1 ($434) | $436.51 | $434.24 | $434.24 | $-2.27 | -0.5% |
| VIA | 7 ($298) | $48.44 | $42.57 | $42.57 | $-41.09 | -12.1% |

⚠️ **The market is CLOSED. The price column is the last trade, which outside
regular hours can be a single thin pre/post-market print — it is NOT a settled
close and must never be recorded as one, quoted as a session move, or used to
decide whether a trailing stop has fired.** Alpaca trailing stops evaluate on
regular-hours trades only. Use the **Prior Settled Close** column for anything
written into memory; re-read live at `market_open`.

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (1): IWM ($114)  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($390), ANF ($185), APPN ($349), ATRC ($295), CDNA ($322), EXPO ($275), RCEL ($420), VIA ($298)
- **Bull's positions** (9): CVX ($863), JNJ ($771), KO ($746), MA ($664), MRK ($687), MRNA ($765), SPY ($275), TGT ($785), V ($434)


---

## Open Orders

| Order ID | Symbol | Side | Qty | Type | Status |
|----------|--------|------|-----|------|--------|
| 9e39fb47… | ANF | sell | 1 | trailing_stop | new |
| 1ab2fcf6… | MRNA | sell | 3 | trailing_stop | new |
| 8eb2e5f0… | EXPO | sell | 3 | trailing_stop | new |
| 81af57ee… | APPN | sell | 6 | trailing_stop | new |
| 4e91a8da… | MA | sell | 1 | trailing_stop | new |
| e9969ece… | ATRC | sell | 5 | trailing_stop | new |
| 5252342b… | RCEL | sell | 21 | trailing_stop | new |
| 1149ce66… | V | sell | 1 | trailing_stop | new |
| cd469620… | VIA | sell | 7 | trailing_stop | new |
| 28312c92… | KO | sell | 8 | trailing_stop | new |
| 9bc10b9b… | AMPL | sell | 20 | trailing_stop | new |
| bc4c3fd4… | CVX | sell | 4 | trailing_stop | new |
| dea7e594… | JNJ | sell | 3 | trailing_stop | new |
| 2eba575a… | CDNA | sell | 4 | trailing_stop | new |
| db547488… | MRK | sell | 5 | trailing_stop | new |
| 4df6cc1d… | TGT | sell | 5 | trailing_stop | new |

---

## Weekly Trade Count

Trades placed this week: 1 / 5 max
Market open: No
