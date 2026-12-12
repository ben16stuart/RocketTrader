# Rocket learning ledger — scorecard

Generated 2026-12-12 09:20. Excess return = stock minus IWM over the same window. **`w` = non-overlapping windows, `names` = distinct stocks — these are the sample sizes. Overlapping daily rows are NOT independent observations** (RESEARCH_GATES §1).

## 1. Signal — does the ranking work?

| Bucket | 5d excess | 10d excess | 20d excess |
|---|---|---|---|
| top 8 |  +1.60% (w=7) |  +1.85% (w=3) | +10.05% (w=1) |
| 9–25 |  +0.16% (w=7) |  +1.07% (w=3) |  -9.08% (w=1) |
| 26+ |  +0.13% (w=7) |  +0.23% (w=3) |  +0.04% (w=1) |

- 5d top 8 minus 26+:  +1.47% over 7 window(s), t +0.67
- 10d top 8 minus 26+:  +1.61% over 3 window(s), t +0.42
- 20d top 8 minus 26+: +10.01% over 1 window(s) (t needs ≥3 windows)

**Rule:** change the score formula only with **≥ 6 non-overlapping 20-day windows** (~6 months) and |t| ≥ 2 on the top-8-minus-26+ spread. One bad (or good) month is one observation.

## 2. Judgment — Rocket's decisions vs IWM (one obs per name per 20 days)

| Decision | names | 5d excess | 10d excess | 20d excess | hit rate 20d |
|---|---|---|---|---|---|
| BUY | 25 |  +0.73% (26) |  +1.51% (23) |  +1.13% (15) | 40% |
| VETO | 19 |  +0.60% (20) |  -0.79% (19) |  -6.17% (15) | 40% |
| EXIT | 15 |  -1.74% (16) |  -2.59% (13) |  -6.04% (6) | 33% |

**BUYs vs random twins** (random picks from the same morning's eligible list, same horizon): 5d: 66th pct (n=26) · 10d: 70th pct (n=23) · 20d: 67th pct (n=15). Above the 95th percentile = evidence of skill; inside 5th–95th = indistinguishable from chance.

- **BUY > 0** → the picks beat IWM.
- **VETO < BUY** → vetoes are helping. **VETO > BUY** across **≥ 10 distinct names** at 20d → Rocket's judgment is subtracting value: loosen the rule behind those vetoes, in writing, citing this table.
- **EXIT < 0** → exits dodged underperformance (good). EXIT > 0 → exits sold names that went on to beat IWM: hold longer / widen the exit rank.

## Recent decisions (last 15)

| date | sym | decision | rank | 20d excess | reason |
|---|---|---|---|---|---|
| 2026-11-30 | XNCR | VETO | 7 |   n/a  | HC sector cap: CDNA/TXG/IOVA hold 3 HC satellites |
| 2026-11-30 | SLN | VETO | 8 |   n/a  | gate FAIL: non-US HQ (United Kingdom) |
| 2026-11-30 | CAKE | EXIT | 38 |   n/a  | rank decay 38 > 25 at W48 review |
| 2026-11-30 | INTA | EXIT | 77 |   n/a  | rank decay 77 > 25 at W48 review |
| 2026-11-30 | VIA | BUY | 10 |   n/a  | Q3 beat, Q4 guide +26-28%, DE, no dilution filings |
| 2026-11-30 | ELF | BUY | 14 |   n/a  | FQ2 beat+raise FY outlook, DE, no dilution filings |
| 2026-12-07 | XNCR | VETO | 3 |   n/a  | binary event: XENITH-UC Ph2b blinded interim guided around year-end 20 |
| 2026-12-07 | SLN | VETO | 5 |   n/a  | gate FAIL non-US HQ (United Kingdom) |
| 2026-12-07 | CON | VETO | 6 |   n/a  | sector cap: Healthcare at 3 satellites after RCEL+ATRC picks (CDNA hel |
| 2026-12-07 | IOVA | EXIT | 162 |   n/a  | rank decay 162 > 25 at W49 review |
| 2026-12-07 | TXG | EXIT | 45 |   n/a  | rank decay 45 > 25 at W49 review |
| 2026-12-07 | APPN | EXIT | 42 |   n/a  | rank decay 42 > 25 at W49 review |
| 2026-12-07 | RCEL | BUY | 2 |   n/a  | Q3 +53% rev, FY26 guide raised, CMS codes final; DE, no offering |
| 2026-12-07 | ATRC | BUY | 4 |   n/a  | Q3 rev +15%, GM +180bp, profitable; DE, no offering |
| 2026-12-07 | OPRT | BUY | 8 |   n/a  | Q3 beat, FY26 outlook raised, first y/y rev growth; DE, ABS is loan fu |
