# Rocket learning ledger — scorecard

Generated 2026-12-26 09:20. Excess return = stock minus IWM over the same window. **`w` = non-overlapping windows, `names` = distinct stocks — these are the sample sizes. Overlapping daily rows are NOT independent observations** (RESEARCH_GATES §1).

## 1. Signal — does the ranking work?

| Bucket | 5d excess | 10d excess | 20d excess |
|---|---|---|---|
| top 8 |  +1.65% (w=9) |  +2.90% (w=4) |  +6.86% (w=2) |
| 9–25 |  +0.03% (w=9) |  +1.47% (w=4) |  -0.23% (w=2) |
| 26+ |  +0.08% (w=9) |  +0.56% (w=4) |  +0.42% (w=2) |

- 5d top 8 minus 26+:  +1.57% over 9 window(s), t +0.92
- 10d top 8 minus 26+:  +2.34% over 4 window(s), t +0.83
- 20d top 8 minus 26+:  +6.44% over 2 window(s) (t needs ≥3 windows)

**Rule:** change the score formula only with **≥ 6 non-overlapping 20-day windows** (~6 months) and |t| ≥ 2 on the top-8-minus-26+ spread. One bad (or good) month is one observation.

## 2. Judgment — Rocket's decisions vs IWM (one obs per name per 20 days)

| Decision | names | 5d excess | 10d excess | 20d excess | hit rate 20d |
|---|---|---|---|---|---|
| BUY | 28 |  +0.75% (27) |  +1.87% (26) |  +2.77% (21) | 48% |
| VETO | 36 |  +0.65% (24) |  -0.64% (19) |  -6.28% (16) | 38% |
| EXIT | 19 |  -2.14% (18) |  -1.52% (16) |  +2.75% (11) | 55% |

**BUYs vs random twins** (random picks from the same morning's eligible list, same horizon): 5d: 59th pct (n=27) · 10d: 81th pct (n=26) · 20d: 82th pct (n=21). Above the 95th percentile = evidence of skill; inside 5th–95th = indistinguishable from chance.

- **BUY > 0** → the picks beat IWM.
- **VETO < BUY** → vetoes are helping. **VETO > BUY** across **≥ 10 distinct names** at 20d → Rocket's judgment is subtracting value: loosen the rule behind those vetoes, in writing, citing this table.
- **EXIT < 0** → exits dodged underperformance (good). EXIT > 0 → exits sold names that went on to beat IWM: hold longer / widen the exit rank.

## Recent decisions (last 15)

| date | sym | decision | rank | 20d excess | reason |
|---|---|---|---|---|---|
| 2026-12-21 | CERT | VETO | 13 |   n/a  | HC sector cap |
| 2026-12-21 | LILAK | VETO | 14 |   n/a  | gate FAIL non-US HQ (Bermuda) |
| 2026-12-21 | LILA | VETO | 15 |   n/a  | gate FAIL non-US HQ (Bermuda) |
| 2026-12-21 | BLKB | VETO | 16 |   n/a  | Tech sector cap |
| 2026-12-21 | EPAM | VETO | 18 |   n/a  | Tech sector cap |
| 2026-12-21 | PCTY | VETO | 19 |   n/a  | Tech sector cap |
| 2026-12-21 | ALRM | VETO | 21 |   n/a  | Tech sector cap |
| 2026-12-21 | AZTA | VETO | 22 |   n/a  | HC sector cap |
| 2026-12-21 | HAE | VETO | 23 |   n/a  | HC sector cap |
| 2026-12-21 | INTA | VETO | 24 |   n/a  | Tech sector cap |
| 2026-12-21 | BILL | VETO | 25 |   n/a  | Tech sector cap |
| 2026-12-21 | MTW | EXIT | 82 |   n/a  | rank decay 82 > 25 at W51 review |
| 2026-12-21 | OPRT | EXIT | 35 |   n/a  | rank decay 35 > 25 at W51 review |
| 2026-12-21 | EXPO | BUY | 20 |   n/a  | Q3 rev +18% beat, guide raised; DE, no dilution |
| 2026-12-21 | SBC | BUY | 32 |   n/a  | Industrials/aesthetic clinic franchisor; DE, no takedown, shelf only |
