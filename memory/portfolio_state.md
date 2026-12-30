# Portfolio State

**Last Updated**: 2026-12-30 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,831.21 |
| Rocket's Allocated Slice (30%) | $2,949.36 |
| Cash Available (shared, pooled) | $1,135.26 |
| Total Invested (both agents) | $8,695.95 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **-$5 (-0.17%)** vs IWM -1.57% · daily loss cap $147: OK |
| **Rocket own book since 7/20** | **+1.13%** vs IWM -10.23% → **+11.36 pts** = market -0.35 · picks +11.71 (t +1.24, beta 1.03) |
| **Rocket own book since 10/6 (new rules)** | **+4.29%** vs IWM -6.73% → **+11.02 pts** = market -0.91 · picks +11.93 (t +1.30, beta 1.14) |
| **Rocket own book since 10/16 (rank→judge)** | **+8.06%** vs IWM -2.97% → **+11.03 pts** = market -0.45 · picks +11.48 (t +1.21, beta 1.15) |
| **Rocket own book this week** | **-0.39%** vs IWM -2.12% → **+1.73 pts** = market -0.15 · picks +1.88 (beta 1.07, last 40d) |
| Rocket return since rebase (SHARED account, not own book) | -2.72% |
| IWM return since rebase | -9.63% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +6.91% |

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

| Symbol | Shares | Entry Price | Price (LIVE, session open) | Prior Settled Close | Unrealized P&L | P&L % |
|--------|--------|-------------|---------------|---------------------|----------------|-------|
| AMPL | 20 ($391) | $17.15 | $19.53 | $19.23 | $+47.60 | +13.9% |
| ANF | 1 ($184) | $193.58 | $184.05 | $189.46 | $-9.53 | -4.9% |
| APPN | 6 ($351) | $56.80 | $58.57 | $57.88 | $+10.62 | +3.1% |
| ATRC | 5 ($303) | $63.68 | $60.54 | $59.82 | $-15.70 | -4.9% |
| CDNA | 4 ($325) | $86.10 | $81.28 | $82.92 | $-19.28 | -5.6% |
| CVX | 4 ($852) | $210.70 | $212.98 | $215.13 | $+9.12 | +1.1% |
| EXPO | 3 ($278) | $94.78 | $92.53 | $93.69 | $-6.75 | -2.4% |
| IWM | 0.4368 ($115) | $267.18 | $262.39 | $266.58 | $-2.09 | -1.8% |
| JNJ | 3 ($774) | $277.80 | $258.00 | $259.80 | $-59.40 | -7.1% |
| KO | 8 ($752) | $95.22 | $94.06 | $94.70 | $-9.33 | -1.2% |
| MA | 1 ($676) | $662.52 | $675.71 | $683.18 | $+13.19 | +2.0% |
| MRK | 5 ($687) | $148.46 | $137.31 | $138.08 | $-55.72 | -7.5% |
| MRNA | 3 ($780) | $234.58 | $259.89 | $251.00 | $+75.95 | +10.8% |
| RCEL | 21 ($417) | $16.54 | $19.87 | $19.90 | $+69.93 | +20.1% |
| SPY | 0.38 ($277) | $699.01 | $729.49 | $736.27 | $+11.58 | +4.4% |
| TGT | 5 ($793) | $152.86 | $158.51 | $161.96 | $+28.25 | +3.7% |
| V | 1 ($442) | $436.51 | $442.47 | $446.89 | $+5.96 | +1.4% |
| VIA | 7 ($300) | $48.44 | $42.86 | $43.00 | $-39.06 | -11.5% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (1): IWM ($115)  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($391), ANF ($184), APPN ($351), ATRC ($303), CDNA ($325), EXPO ($278), RCEL ($417), VIA ($300)
- **Bull's positions** (9): CVX ($852), JNJ ($774), KO ($752), MA ($676), MRK ($687), MRNA ($780), SPY ($277), TGT ($793), V ($442)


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
Market open: Yes
