# Portfolio State

**Last Updated**: 2026-12-28 20:59 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,782.19 |
| Rocket's Allocated Slice (30%) | $2,934.66 |
| Cash Available (shared, pooled) | $1,135.30 |
| Total Invested (both agents) | $8,646.89 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **-$35 (-1.20%)** vs IWM -0.32% · daily loss cap $147: OK |
| **Rocket own book since 7/20** | **+0.30%** vs IWM -8.59% → **+8.89 pts** = market -0.41 · picks +9.30 (t +1.00, beta 1.05) |
| **Rocket own book since 10/6 (new rules)** | **+3.43%** vs IWM -5.02% → **+8.45 pts** = market -0.78 · picks +9.23 (t +1.03, beta 1.15) |
| **Rocket own book since 10/16 (rank→judge)** | **+7.17%** vs IWM -1.19% → **+8.37 pts** = market -0.21 · picks +8.58 (t +0.93, beta 1.17) |
| **Rocket own book this week** | **-1.20%** vs IWM -0.32% → **-0.88 pts** = market -0.04 · picks -0.84 (beta 1.13, last 40d) |
| Rocket return since rebase (SHARED account, not own book) | -3.20% |
| IWM return since rebase | -7.97% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.77% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 85.9% | must be >= 50.0% |
| Core (IWM) | 4.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 10.1% | buffer only (<= 10%) |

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
| AMPL | 20 ($378) | $17.15 | $18.93 | $19.17 | $+35.50 | +10.3% |
| ANF | 1 ($193) | $193.58 | $192.82 | $186.39 | $-0.76 | -0.4% |
| APPN | 6 ($342) | $56.80 | $57.02 | $56.74 | $+1.32 | +0.4% |
| ATRC | 5 ($293) | $63.68 | $58.58 | $60.19 | $-25.50 | -8.0% |
| CDNA | 4 ($325) | $86.10 | $81.31 | $82.63 | $-19.16 | -5.6% |
| CVX | 4 ($853) | $210.70 | $213.35 | $209.73 | $+10.60 | +1.3% |
| EXPO | 3 ($283) | $94.78 | $94.33 | $94.36 | $-1.35 | -0.5% |
| IWM | 0.4368 ($117) | $267.18 | $267.19 | $268.07 | $+0.01 | +0.0% |
| JNJ | 3 ($777) | $277.80 | $259.15 | $257.76 | $-55.95 | -6.7% |
| KO | 8 ($759) | $95.22 | $94.90 | $94.07 | $-2.57 | -0.3% |
| MA | 1 ($682) | $662.52 | $682.12 | $685.49 | $+19.60 | +3.0% |
| MRK | 5 ($692) | $148.46 | $138.33 | $138.86 | $-50.64 | -6.8% |
| MRNA | 3 ($705) | $234.58 | $235.03 | $250.86 | $+1.36 | +0.2% |
| RCEL | 21 ($411) | $16.54 | $19.59 | $19.57 | $+64.05 | +18.4% |
| SPY | 0.38 ($281) | $699.01 | $738.80 | $740.23 | $+15.12 | +5.7% |
| TGT | 5 ($812) | $152.86 | $162.38 | $157.95 | $+47.62 | +6.2% |
| V | 1 ($447) | $436.51 | $446.87 | $447.41 | $+10.36 | +2.4% |
| VIA | 7 ($296) | $48.44 | $42.31 | $42.12 | $-42.88 | -12.6% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (1): IWM ($117)  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($378), ANF ($193), APPN ($342), ATRC ($293), CDNA ($325), EXPO ($283), RCEL ($411), VIA ($296)
- **Bull's positions** (9): CVX ($853), JNJ ($777), KO ($759), MA ($682), MRK ($692), MRNA ($705), SPY ($281), TGT ($812), V ($447)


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
