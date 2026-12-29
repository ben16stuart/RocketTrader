# Portfolio State

**Last Updated**: 2026-12-29 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,864.84 |
| Rocket's Allocated Slice (30%) | $2,959.45 |
| Cash Available (shared, pooled) | $1,135.26 |
| Total Invested (both agents) | $8,729.58 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **+$28 (+0.96%)** vs IWM -0.20% · daily loss cap $148: OK |
| **Rocket own book since 7/20** | **+1.27%** vs IWM -8.77% → **+10.04 pts** = market -0.41 · picks +10.45 (t +1.11, beta 1.05) |
| **Rocket own book since 10/6 (new rules)** | **+4.43%** vs IWM -5.21% → **+9.64 pts** = market -0.80 · picks +10.44 (t +1.15, beta 1.15) |
| **Rocket own book since 10/16 (rank→judge)** | **+8.20%** vs IWM -1.39% → **+9.60 pts** = market -0.24 · picks +9.84 (t +1.05, beta 1.17) |
| **Rocket own book this week** | **-0.25%** vs IWM -0.52% → **+0.27 pts** = market -0.05 · picks +0.32 (beta 1.09, last 40d) |
| Rocket return since rebase (SHARED account, not own book) | -2.38% |
| IWM return since rebase | -8.16% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +5.78% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 86.2% | must be >= 50.0% |
| Core (IWM) | 3.9% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 9.9% | buffer only (<= 10%) |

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
| AMPL | 20 ($384) | $17.15 | $19.23 | $18.91 | $+41.50 | +12.1% |
| ANF | 1 ($189) | $193.58 | $189.42 | $193.04 | $-4.16 | -2.1% |
| APPN | 6 ($347) | $56.80 | $57.78 | $57.10 | $+5.91 | +1.7% |
| ATRC | 5 ($299) | $63.68 | $59.79 | $58.60 | $-19.45 | -6.1% |
| CDNA | 4 ($332) | $86.10 | $82.98 | $81.28 | $-12.48 | -3.6% |
| CVX | 4 ($860) | $210.70 | $215.02 | $213.21 | $+17.28 | +2.1% |
| EXPO | 3 ($281) | $94.78 | $93.73 | $94.28 | $-3.15 | -1.1% |
| IWM | 0.4368 ($116) | $267.18 | $266.68 | $267.21 | $-0.22 | -0.2% |
| JNJ | 3 ($779) | $277.80 | $259.80 | $259.13 | $-54.00 | -6.5% |
| KO | 8 ($758) | $95.22 | $94.75 | $94.86 | $-3.73 | -0.5% |
| MA | 1 ($684) | $662.52 | $684.01 | $682.01 | $+21.49 | +3.2% |
| MRK | 5 ($690) | $148.46 | $138.06 | $138.22 | $-51.99 | -7.0% |
| MRNA | 3 ($753) | $234.58 | $250.97 | $234.82 | $+49.16 | +7.0% |
| RCEL | 21 ($418) | $16.54 | $19.89 | $19.61 | $+70.45 | +20.3% |
| SPY | 0.38 ($280) | $699.01 | $736.38 | $738.58 | $+14.20 | +5.3% |
| TGT | 5 ($811) | $152.86 | $162.14 | $162.17 | $+46.40 | +6.1% |
| V | 1 ($447) | $436.51 | $446.86 | $447.08 | $+10.35 | +2.4% |
| VIA | 7 ($300) | $48.44 | $42.92 | $42.30 | $-38.64 | -11.4% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (1): IWM ($116)  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($384), ANF ($189), APPN ($347), ATRC ($299), CDNA ($332), EXPO ($281), RCEL ($418), VIA ($300)
- **Bull's positions** (9): CVX ($860), JNJ ($779), KO ($758), MA ($684), MRK ($690), MRNA ($753), SPY ($280), TGT ($811), V ($447)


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
