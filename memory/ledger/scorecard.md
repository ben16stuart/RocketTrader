# Rocket learning ledger — scorecard

Generated 2026-12-05 09:20. Excess return = stock minus IWM over the same window. **`w` = non-overlapping windows, `names` = distinct stocks — these are the sample sizes. Overlapping daily rows are NOT independent observations** (RESEARCH_GATES §1).

## 1. Signal — does the ranking work?

| Bucket | 5d excess | 10d excess | 20d excess |
|---|---|---|---|
| top 8 |  +1.25% (w=6) |  +1.85% (w=3) | +10.05% (w=1) |
| 9–25 |  -0.33% (w=6) |  +1.07% (w=3) |  -9.08% (w=1) |
| 26+ |  -0.03% (w=6) |  +0.23% (w=3) |  +0.04% (w=1) |

- 5d top 8 minus 26+:  +1.28% over 6 window(s), t +0.49
- 10d top 8 minus 26+:  +1.61% over 3 window(s), t +0.42
- 20d top 8 minus 26+: +10.01% over 1 window(s) (t needs ≥3 windows)

**Rule:** change the score formula only with **≥ 6 non-overlapping 20-day windows** (~6 months) and |t| ≥ 2 on the top-8-minus-26+ spread. One bad (or good) month is one observation.

## 2. Judgment — Rocket's decisions vs IWM (one obs per name per 20 days)

| Decision | names | 5d excess | 10d excess | 20d excess | hit rate 20d |
|---|---|---|---|---|---|
| BUY | 22 |  +0.77% (23) |  +1.82% (20) |  +0.61% (13) | 38% |
| VETO | 18 |  +0.56% (19) |  -1.09% (17) |  -8.25% (12) | 33% |
| EXIT | 13 |  -2.24% (13) |  -4.99% (10) | -12.69% (4) | 0% |

**BUYs vs random twins** (random picks from the same morning's eligible list, same horizon): 5d: 64th pct (n=23) · 10d: 75th pct (n=20) · 20d: 61th pct (n=13). Above the 95th percentile = evidence of skill; inside 5th–95th = indistinguishable from chance.

- **BUY > 0** → the picks beat IWM.
- **VETO < BUY** → vetoes are helping. **VETO > BUY** across **≥ 10 distinct names** at 20d → Rocket's judgment is subtracting value: loosen the rule behind those vetoes, in writing, citing this table.
- **EXIT < 0** → exits dodged underperformance (good). EXIT > 0 → exits sold names that went on to beat IWM: hold longer / widen the exit rank.

## Recent decisions (last 15)

| date | sym | decision | rank | 20d excess | reason |
|---|---|---|---|---|---|
| 2026-11-23 | SLN | VETO | 2 |   n/a  | gate FAIL: non-US HQ (United Kingdom) |
| 2026-11-23 | RCEL | VETO | 4 |   n/a  | HC sector cap: CDNA/TXG/IOVA hold 3 HC satellites |
| 2026-11-23 | ATRC | VETO | 6 |   n/a  | HC sector cap: CDNA/TXG/IOVA hold 3 HC satellites |
| 2026-11-23 | UTZ | VETO | 7 |   n/a  | pending going-private deal pins the price |
| 2026-11-23 | PAYS | EXIT | 29 |   n/a  | rank decay 29 > 25 at W47 review |
| 2026-11-23 | INTA | BUY | 10 |   n/a  | Q1 FY27 beat, DE, no dilution/S-3; replaces PAYS; half size (VIX 26.8) |
| 2026-11-30 | RCEL | VETO | 1 |   n/a  | HC sector cap: CDNA/TXG/IOVA hold 3 HC satellites |
| 2026-11-30 | ATRC | VETO | 3 |   n/a  | HC sector cap: CDNA/TXG/IOVA hold 3 HC satellites |
| 2026-11-30 | ECO | VETO | 4 |   n/a  | gate FAIL: non-US HQ (Greece) |
| 2026-11-30 | XNCR | VETO | 7 |   n/a  | HC sector cap: CDNA/TXG/IOVA hold 3 HC satellites |
| 2026-11-30 | SLN | VETO | 8 |   n/a  | gate FAIL: non-US HQ (United Kingdom) |
| 2026-11-30 | CAKE | EXIT | 38 |   n/a  | rank decay 38 > 25 at W48 review |
| 2026-11-30 | INTA | EXIT | 77 |   n/a  | rank decay 77 > 25 at W48 review |
| 2026-11-30 | VIA | BUY | 10 |   n/a  | Q3 beat, Q4 guide +26-28%, DE, no dilution filings |
| 2026-11-30 | ELF | BUY | 14 |   n/a  | FQ2 beat+raise FY outlook, DE, no dilution filings |
