# Rocket learning ledger — scorecard

Generated 2026-12-19 09:20. Excess return = stock minus IWM over the same window. **`w` = non-overlapping windows, `names` = distinct stocks — these are the sample sizes. Overlapping daily rows are NOT independent observations** (RESEARCH_GATES §1).

## 1. Signal — does the ranking work?

| Bucket | 5d excess | 10d excess | 20d excess |
|---|---|---|---|
| top 8 |  +1.74% (w=8) |  +2.90% (w=4) |  +6.86% (w=2) |
| 9–25 |  +0.06% (w=8) |  +1.45% (w=4) |  -0.03% (w=2) |
| 26+ |  +0.16% (w=8) |  +0.56% (w=4) |  +0.43% (w=2) |

- 5d top 8 minus 26+:  +1.57% over 8 window(s), t +0.82
- 10d top 8 minus 26+:  +2.34% over 4 window(s), t +0.82
- 20d top 8 minus 26+:  +6.44% over 2 window(s) (t needs ≥3 windows)

**Rule:** change the score formula only with **≥ 6 non-overlapping 20-day windows** (~6 months) and |t| ≥ 2 on the top-8-minus-26+ spread. One bad (or good) month is one observation.

## 2. Judgment — Rocket's decisions vs IWM (one obs per name per 20 days)

| Decision | names | 5d excess | 10d excess | 20d excess | hit rate 20d |
|---|---|---|---|---|---|
| BUY | 26 |  +0.75% (27) |  +1.87% (26) |  +3.43% (20) | 50% |
| VETO | 24 |  +0.57% (25) |  -0.59% (20) |  -5.50% (17) | 41% |
| EXIT | 17 |  -2.14% (18) |  -1.52% (16) |  -3.41% (10) | 50% |

**BUYs vs random twins** (random picks from the same morning's eligible list, same horizon): 5d: 59th pct (n=27) · 10d: 81th pct (n=26) · 20d: 84th pct (n=20). Above the 95th percentile = evidence of skill; inside 5th–95th = indistinguishable from chance.

- **BUY > 0** → the picks beat IWM.
- **VETO < BUY** → vetoes are helping. **VETO > BUY** across **≥ 10 distinct names** at 20d → Rocket's judgment is subtracting value: loosen the rule behind those vetoes, in writing, citing this table.
- **EXIT < 0** → exits dodged underperformance (good). EXIT > 0 → exits sold names that went on to beat IWM: hold longer / widen the exit rank.

## Recent decisions (last 15)

| date | sym | decision | rank | 20d excess | reason |
|---|---|---|---|---|---|
| 2026-12-07 | APPN | EXIT | 42 |   n/a  | rank decay 42 > 25 at W49 review |
| 2026-12-07 | RCEL | BUY | 2 |   n/a  | Q3 +53% rev, FY26 guide raised, CMS codes final; DE, no offering |
| 2026-12-07 | ATRC | BUY | 4 |   n/a  | Q3 rev +15%, GM +180bp, profitable; DE, no offering |
| 2026-12-07 | OPRT | BUY | 8 |   n/a  | Q3 beat, FY26 outlook raised, first y/y rev growth; DE, ABS is loan fu |
| 2026-12-14 | XNCR | VETO | 2 |   n/a  | sector cap: Healthcare at 3 (CDNA, RCEL, ATRC held); XENITH-UC interim |
| 2026-12-14 | XERS | VETO | 5 |   n/a  | sector cap: Healthcare at 3 (CDNA, RCEL, ATRC held) |
| 2026-12-14 | SLN | VETO | 6 |   n/a  | gate FAIL non-US HQ (United Kingdom) |
| 2026-12-14 | PEPG | VETO | 7 |   n/a  | sector cap: Healthcare at 3 (CDNA, RCEL, ATRC held) |
| 2026-12-14 | NIQ | VETO | 10 |   n/a  | non-US incorporation (Irish plc, EDGAR L2) |
| 2026-12-14 | RSKD | VETO | 11 |   n/a  | non-US incorporation (Israel, EDGAR L3) |
| 2026-12-14 | COTY | VETO | 22 |   n/a  | judgment: -17% on 12/10 with no dated cause, near $3 floor, strategic- |
| 2026-12-14 | CBRL | EXIT | 186 |   n/a  | rank decay 186 > 25 at W50 review |
| 2026-12-14 | ELF | EXIT | 27 |   n/a  | rank decay 27 > 25 at W50 review |
| 2026-12-14 | APPN | BUY | 13 |   n/a  | Re-entry: Q3 NRR 120%, no offering; Tech sector |
| 2026-12-14 | MTW | BUY | 24 |   n/a  | Q3 rev +10.9%, FY guide raised; no S-1/S-3 |
