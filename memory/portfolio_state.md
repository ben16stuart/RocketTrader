# Portfolio State

**Last Updated**: 2026-12-23 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,744.35 |
| Rocket's Allocated Slice (30%) | $2,923.30 |
| Cash Available (shared, pooled) | $912.56 |
| Total Invested (both agents) | $8,831.79 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **-$44 (-1.51%)** vs IWM -0.30% · daily loss cap $146: OK |
| **Rocket own book since 7/20** | **+1.13%** vs IWM -8.73% → **+9.86 pts** = market -0.47 · picks +10.33 (t +1.11, beta 1.05) |
| **Rocket own book since 10/6 (new rules)** | **+4.29%** vs IWM -5.17% → **+9.46 pts** = market -0.85 · picks +10.31 (t +1.15, beta 1.16) |
| **Rocket own book since 10/16 (rank→judge)** | **+8.06%** vs IWM -1.35% → **+9.41 pts** = market -0.25 · picks +9.66 (t +1.05, beta 1.18) |
| **Rocket own book this week** | **-1.07%** vs IWM -0.01% → **-1.06 pts** = market -0.00 · picks -1.06 (beta 1.16, last 40d) |
| Rocket return since rebase (SHARED account, not own book) | -3.58% |
| IWM return since rebase | -8.11% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.53% |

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

| Symbol | Shares | Entry Price | Price (LIVE, session open) | Prior Settled Close | Unrealized P&L | P&L % |
|--------|--------|-------------|---------------|---------------------|----------------|-------|
| AMPL | 20 ($378) | $17.15 | $18.92 | $19.41 | $+35.40 | +10.3% |
| APPN | 6 ($342) | $56.80 | $56.98 | $56.92 | $+1.08 | +0.3% |
| ATRC | 5 ($300) | $63.68 | $59.95 | $60.95 | $-18.62 | -5.9% |
| CDNA | 4 ($330) | $86.10 | $82.60 | $86.16 | $-14.01 | -4.1% |
| CVX | 4 ($834) | $210.70 | $208.38 | $208.29 | $-9.26 | -1.1% |
| EXPO | 3 ($279) | $94.78 | $93.15 | $94.78 | $-4.88 | -1.7% |
| ILMN | 4 ($928) | $195.98 | $232.04 | $232.47 | $+144.24 | +18.4% |
| JNJ | 3 ($768) | $277.80 | $256.08 | $254.42 | $-65.16 | -7.8% |
| KO | 8 ($749) | $95.22 | $93.60 | $93.28 | $-12.97 | -1.7% |
| MA | 1 ($673) | $662.52 | $673.33 | $669.88 | $+10.81 | +1.6% |
| MRK | 5 ($691) | $148.46 | $138.21 | $136.19 | $-51.24 | -6.9% |
| RCEL | 21 ($407) | $16.54 | $19.37 | $19.08 | $+59.43 | +17.1% |
| SBC | 53 ($339) | $6.55 | $6.39 | $6.31 | $-8.21 | -2.4% |
| SPY | 0.38 ($279) | $699.01 | $734.31 | $728.70 | $+13.42 | +5.1% |
| TGT | 5 ($800) | $152.86 | $160.08 | $160.64 | $+36.10 | +4.7% |
| V | 1 ($441) | $436.51 | $440.53 | $438.72 | $+4.02 | +0.9% |
| VIA | 7 ($293) | $48.44 | $41.87 | $42.20 | $-45.99 | -13.6% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($378), APPN ($342), ATRC ($300), CDNA ($330), EXPO ($279), RCEL ($407), SBC ($339), VIA ($293)
- **Bull's positions** (9): CVX ($834), ILMN ($928), JNJ ($768), KO ($749), MA ($673), MRK ($691), SPY ($279), TGT ($800), V ($441)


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
