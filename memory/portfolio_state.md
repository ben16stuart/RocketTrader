# Portfolio State

**Last Updated**: 2026-12-15 20:58 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,390.88 |
| Rocket's Allocated Slice (30%) | $2,817.26 |
| Cash Available (shared, pooled) | $858.13 |
| Total Invested (both agents) | $8,532.75 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **-$44 (-1.55%)** vs IWM -1.71% · daily loss cap $141: OK |
| **Rocket own book since 7/20** | **-2.53%** vs IWM -12.27% → **+9.74 pts** |
| **Rocket own book since 10/6 (new rules)** | **+0.51%** vs IWM -8.85% → **+9.36 pts** |
| **Rocket own book this week** | **-1.11%** vs IWM -2.58% → **+1.47 pts** |
| Rocket return since rebase (SHARED account, not own book) | -7.07% |
| IWM return since rebase | -12.05% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +4.98% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 92.9% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 7.1% | buffer only (<= 10%) |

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
| AMPL | 20 ($376) | $17.15 | $18.82 | $18.46 | $+33.40 | +9.7% |
| APPN | 6 ($328) | $56.80 | $54.63 | $55.69 | $-13.02 | -3.8% |
| ATRC | 5 ($306) | $63.68 | $61.30 | $60.15 | $-11.90 | -3.7% |
| CDNA | 4 ($326) | $86.10 | $81.59 | $82.85 | $-18.04 | -5.2% |
| CVX | 4 ($766) | $210.70 | $191.53 | $196.88 | $-76.68 | -9.1% |
| ILMN | 4 ($843) | $195.98 | $210.80 | $200.84 | $+59.28 | +7.6% |
| JNJ | 3 ($768) | $277.80 | $255.90 | $259.54 | $-65.72 | -7.9% |
| KO | 8 ($747) | $95.22 | $93.38 | $93.43 | $-14.73 | -1.9% |
| MA | 1 ($640) | $662.52 | $640.41 | $656.65 | $-22.11 | -3.3% |
| MRK | 5 ($680) | $148.46 | $135.91 | $138.99 | $-62.74 | -8.5% |
| MTW | 15 ($327) | $23.19 | $21.78 | $21.77 | $-21.15 | -6.1% |
| OPRT | 31 ($304) | $11.48 | $9.80 | $10.40 | $-52.08 | -14.6% |
| RCEL | 21 ($375) | $16.54 | $17.87 | $18.26 | $+27.93 | +8.0% |
| SPY | 0.38 ($262) | $699.01 | $689.19 | $697.43 | $-3.73 | -1.4% |
| TGT | 5 ($793) | $152.86 | $158.61 | $162.87 | $+28.75 | +3.8% |
| V | 1 ($417) | $436.51 | $416.67 | $428.69 | $-19.84 | -4.5% |
| VIA | 7 ($274) | $48.44 | $39.20 | $41.92 | $-64.72 | -19.1% |

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($376), APPN ($328), ATRC ($306), CDNA ($326), MTW ($327), OPRT ($304), RCEL ($375), VIA ($274)
- **Bull's positions** (9): CVX ($766), ILMN ($843), JNJ ($768), KO ($747), MA ($640), MRK ($680), SPY ($262), TGT ($793), V ($417)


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
