# Portfolio State

**Last Updated**: 2026-12-22 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,753.28 |
| Rocket's Allocated Slice (30%) | $2,925.98 |
| Cash Available (shared, pooled) | $912.56 |
| Total Invested (both agents) | $8,840.72 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **-$18 (-0.60%)** vs IWM -0.65% · daily loss cap $146: OK |
| **Rocket own book since 7/20** | **+2.06%** vs IWM -9.06% → **+11.12 pts** = market -0.47 · picks +11.59 (t +1.25, beta 1.05) |
| **Rocket own book since 10/6 (new rules)** | **+5.25%** vs IWM -5.51% → **+10.75 pts** = market -0.89 · picks +11.65 (t +1.30, beta 1.16) |
| **Rocket own book since 10/16 (rank→judge)** | **+9.05%** vs IWM -1.70% → **+10.75 pts** = market -0.31 · picks +11.06 (t +1.20, beta 1.18) |
| **Rocket own book this week** | **-0.16%** vs IWM -0.36% → **+0.20 pts** = market -0.07 · picks +0.27 (beta 1.18, last 40d) |
| Rocket return since rebase (SHARED account, not own book) | -3.49% |
| IWM return since rebase | -8.45% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.96% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 92.1% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 7.9% | buffer only (<= 10%) |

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
| AMPL | 20 ($388) | $17.15 | $19.39 | $19.39 | $+44.90 | +13.1% |
| APPN | 6 ($342) | $56.80 | $56.98 | $54.56 | $+1.05 | +0.3% |
| ATRC | 5 ($304) | $63.68 | $60.90 | $62.49 | $-13.90 | -4.4% |
| CDNA | 4 ($345) | $86.10 | $86.17 | $92.89 | $+0.26 | +0.1% |
| CVX | 4 ($834) | $210.70 | $208.49 | $204.29 | $-8.86 | -1.1% |
| EXPO | 3 ($285) | $94.78 | $94.88 | $93.25 | $+0.30 | +0.1% |
| ILMN | 4 ($930) | $195.98 | $232.51 | $237.82 | $+146.12 | +18.6% |
| JNJ | 3 ($764) | $277.80 | $254.80 | $254.43 | $-69.00 | -8.3% |
| KO | 8 ($747) | $95.22 | $93.33 | $92.78 | $-15.17 | -2.0% |
| MA | 1 ($670) | $662.52 | $670.42 | $658.99 | $+7.90 | +1.2% |
| MRK | 5 ($681) | $148.46 | $136.21 | $136.08 | $-61.24 | -8.2% |
| RCEL | 21 ($402) | $16.54 | $19.16 | $19.00 | $+55.02 | +15.8% |
| SBC | 53 ($334) | $6.55 | $6.31 | $6.43 | $-12.72 | -3.7% |
| SPY | 0.38 ($277) | $699.01 | $729.01 | $731.48 | $+11.40 | +4.3% |
| TGT | 5 ($803) | $152.86 | $160.57 | $159.19 | $+38.55 | +5.0% |
| V | 1 ($439) | $436.51 | $439.00 | $432.70 | $+2.49 | +0.6% |
| VIA | 7 ($295) | $48.44 | $42.16 | $42.00 | $-43.99 | -13.0% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($388), APPN ($342), ATRC ($304), CDNA ($345), EXPO ($285), RCEL ($402), SBC ($334), VIA ($295)
- **Bull's positions** (9): CVX ($834), ILMN ($930), JNJ ($764), KO ($747), MA ($670), MRK ($681), SPY ($277), TGT ($803), V ($439)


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
