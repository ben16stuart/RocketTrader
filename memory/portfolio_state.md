# Portfolio State

**Last Updated**: 2026-12-05 16:20 UTC
**Account**: Alpaca Paper Trading — SHARED with Bull (merged 2026-07-20)

---

## Account Summary

| Metric | Value |
|--------|-------|
| Shared Account Value (Bull + Rocket) | $9,957.46 |
| Rocket's Allocated Slice (30%) | $2,987.24 |
| Cash Available (shared, pooled) | $544.72 |
| Total Invested (both agents) | $9,412.74 |
| Unrealized P&L (shared) | $+0.00 |
| **Rocket own book TODAY** | **-$7 (-0.24%)** vs IWM -0.33% · daily loss cap $149: OK |
| **Rocket own book since 7/20** | **+4.19%** vs IWM -5.65% → **+9.84 pts** |
| **Rocket own book since 10/6 (new rules)** | **+7.44%** vs IWM -1.97% → **+9.41 pts** |
| **Rocket own book this week** | **+2.99%** vs IWM +0.73% → **+2.25 pts** |
| Rocket return since rebase (SHARED account, not own book) | -1.47% |
| IWM return since rebase | -5.40% |
| Shared account vs IWM (not Rocket's own — use the bold rows) | +3.93% |

### Deployment — Satellite Floor

| Sleeve | % of slice | Rule |
|--------|-----------|------|
| **Satellites (stock picks)** | 93.7% | must be >= 50.0% |
| Core (IWM) | 0.0% | absorbs the leftover (no cap since 2026-10-06) |
| Cash | 6.3% | buffer only (<= 10%) |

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
| AMPL | 20 ($391) | $17.15 | $19.53 | $19.53 | $+47.60 | +13.9% |
| APPN | 6 ($336) | $51.73 | $56.05 | $56.05 | $+25.92 | +8.4% |
| CBRL | 5 ($375) | $67.16 | $75.03 | $75.03 | $+39.35 | +11.7% |
| CDNA | 4 ($333) | $86.10 | $83.24 | $83.24 | $-11.44 | -3.3% |
| CVX | 4 ($849) | $210.70 | $212.31 | $212.31 | $+6.44 | +0.8% |
| ELF | 3 ($371) | $111.06 | $123.65 | $123.65 | $+37.77 | +11.3% |
| ILMN | 4 ($843) | $195.98 | $210.75 | $210.75 | $+59.08 | +7.5% |
| IOVA | 44 ($315) | $7.70 | $7.16 | $7.16 | $-23.63 | -7.0% |
| JNJ | 3 ($805) | $277.80 | $268.29 | $268.29 | $-28.53 | -3.4% |
| KO | 8 ($766) | $95.22 | $95.72 | $95.72 | $+3.99 | +0.5% |
| MRK | 5 ($723) | $148.46 | $144.56 | $144.56 | $-19.49 | -2.6% |
| PANW | 2 ($933) | $318.08 | $466.61 | $466.61 | $+297.06 | +46.7% |
| TGT | 5 ($884) | $152.86 | $176.84 | $176.84 | $+119.90 | +15.7% |
| TXG | 6 ($365) | $55.86 | $60.79 | $60.79 | $+29.58 | +8.8% |
| VIA | 7 ($312) | $48.44 | $44.63 | $44.63 | $-26.67 | -7.9% |
| XOM | 5 ($812) | $164.24 | $162.30 | $162.30 | $-9.70 | -1.2% |

⚠️ **The market is CLOSED. The price column is the last trade, which outside
regular hours can be a single thin pre/post-market print — it is NOT a settled
close and must never be recorded as one, quoted as a session move, or used to
decide whether a trailing stop has fired.** Alpaca trailing stops evaluate on
regular-hours trades only. Use the **Prior Settled Close** column for anything
written into memory; re-read live at `market_open`.

---

## Position Reconciliation

✅ **Balanced.** Every live position is attributed.

- **Rocket's core** (0): none  — benchmark sleeve; no stop, exempt from position limits
- **Rocket's satellites** (8): AMPL ($391), APPN ($336), CBRL ($375), CDNA ($333), ELF ($371), IOVA ($315), TXG ($365), VIA ($312)
- **Bull's positions** (8): CVX ($849), ILMN ($843), JNJ ($805), KO ($766), MRK ($723), PANW ($933), TGT ($884), XOM ($812)


---

## Open Orders

| Order ID | Symbol | Side | Qty | Type | Status |
|----------|--------|------|-----|------|--------|
| 3e7d5900… | ELF | sell | 3 | trailing_stop | new |
| cd469620… | VIA | sell | 7 | trailing_stop | new |
| a2ae8b6b… | ILMN | sell | 4 | trailing_stop | new |
| c4a03799… | APPN | sell | 6 | trailing_stop | new |
| 28312c92… | KO | sell | 8 | trailing_stop | new |
| 39ae6bab… | CBRL | sell | 5 | trailing_stop | new |
| f2eb8105… | IOVA | sell | 44 | trailing_stop | new |
| ab2f8825… | TXG | sell | 6 | trailing_stop | new |
| 9bc10b9b… | AMPL | sell | 20 | trailing_stop | new |
| 402787f0… | XOM | sell | 5 | trailing_stop | new |
| bc4c3fd4… | CVX | sell | 4 | trailing_stop | new |
| dea7e594… | JNJ | sell | 3 | trailing_stop | new |
| a5a7524a… | PANW | sell | 2 | trailing_stop | new |
| 2eba575a… | CDNA | sell | 4 | trailing_stop | new |
| db547488… | MRK | sell | 5 | trailing_stop | new |
| 4df6cc1d… | TGT | sell | 5 | trailing_stop | new |

---

## Weekly Trade Count

Trades placed this week: 2 / 5 max
Market open: No
