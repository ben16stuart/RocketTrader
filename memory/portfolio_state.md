# Portfolio State

**Last Updated**: 2026-12-31 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,768.62 |
| Rocket's Allocated Slice (30%) | $2,930.59 |
| Cash Available (shared, pooled) | $1,135.26 |
| Total Invested (both agents) | $8,633.36 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **-$16 (-0.54%)** vs IWM -0.90% · daily loss cap $147: OK |
| **Rocket own book since 7/20** | **+0.59%** vs IWM -11.02% → **+11.61 pts** = market -0.36 · picks +11.97 (t +1.27, beta 1.03) |
| **Rocket own book since 10/6 (new rules)** | **+3.72%** vs IWM -7.55% → **+11.27 pts** = market -1.02 · picks +12.29 (t +1.34, beta 1.13) |
| **Rocket own book since 10/16 (rank→judge)** | **+7.48%** vs IWM -3.82% → **+11.30 pts** = market -0.57 · picks +11.88 (t +1.26, beta 1.15) |
| **Rocket own book this week** | **-0.92%** vs IWM -2.97% → **+2.05 pts** = market -0.19 · picks +2.24 (beta 1.06, last 40d) |
| Rocket return since rebase (SHARED account, not own book) | -3.34% |
| IWM return since rebase | -10.42% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +7.08% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 86.5% | must be >= 50.0% |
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
| AMPL | 20 ($391) | $17.15 | $19.54 | $19.54 | $+47.70 | +13.9% |
| ANF | 1 ($185) | $193.58 | $185.45 | $184.36 | $-8.13 | -4.2% |
| APPN | 6 ($349) | $56.80 | $58.09 | $58.58 | $+7.77 | +2.3% |
| ATRC | 5 ($295) | $63.68 | $58.95 | $60.45 | $-23.68 | -7.4% |
| CDNA | 4 ($322) | $86.10 | $80.43 | $81.19 | $-22.68 | -6.6% |
| CVX | 4 ($862) | $210.70 | $215.42 | $213.12 | $+18.88 | +2.2% |
| EXPO | 3 ($275) | $94.78 | $91.68 | $92.51 | $-9.30 | -3.3% |
| IWM | 0.4368 ($114) | $267.18 | $260.10 | $262.45 | $-3.09 | -2.6% |
| JNJ | 3 ($770) | $277.80 | $256.56 | $257.93 | $-63.70 | -7.6% |
| KO | 8 ($746) | $95.22 | $93.23 | $94.11 | $-15.89 | -2.1% |
| MA | 1 ($665) | $662.52 | $664.56 | $676.52 | $+2.04 | +0.3% |
| MRK | 5 ($685) | $148.46 | $137.08 | $137.20 | $-56.89 | -7.7% |
| MRNA | 3 ($765) | $234.58 | $255.15 | $259.88 | $+61.72 | +8.8% |
| RCEL | 21 ($420) | $16.54 | $20.00 | $19.92 | $+72.66 | +20.9% |
| SPY | 0.38 ($275) | $699.01 | $722.85 | $729.61 | $+9.06 | +3.4% |
| TGT | 5 ($784) | $152.86 | $156.72 | $158.41 | $+19.32 | +2.5% |
| V | 1 ($435) | $436.51 | $434.57 | $443.11 | $-1.94 | -0.4% |
| VIA | 7 ($298) | $48.44 | $42.56 | $42.79 | $-41.16 | -12.1% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (1): IWM ($114)  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($391), ANF ($185), APPN ($349), ATRC ($295), CDNA ($322), EXPO ($275), RCEL ($420), VIA ($298)
- **Bull's positions** (9): CVX ($862), JNJ ($770), KO ($746), MA ($665), MRK ($685), MRNA ($765), SPY ($275), TGT ($784), V ($435)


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
