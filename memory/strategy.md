# Rocket Strategy — Evolving Edge Thesis

> 🔁 **2026-10-17 — REBUILT AS RANK → JUDGE (Ben: "rebuild rocket tonight").** Read CLAUDE.md
> "How Rocket Picks Stocks" before anything else. Selection = `scripts/rank_screen.py` (6-1 month
> momentum ÷ vol, ~1,800 small caps $150M–$10B) → your judgment → up to 8 satellites at ~12%, 25%
> trailing stop, no profit ladders, exits on stop / thesis break / weekly rank > 25. Every BUY, top-8
> VETO and non-stop EXIT is logged with `scripts/candidate_ledger.py` and scored vs IWM.
> Why: 22 straight sessions below the 50% floor (9/17–10/16), 0% in stocks after 10/5. The checklist
> below rejected nearly everything and nothing measured what it rejected.
> Evidence (scratch backtest 2020-01 → 2026-10, top 8, weekly, 20 bp costs, survivorship-biased so
> relative only): 6-1 momentum ÷ vol beat IWM 5 of 7 years with no stop (+11.6%/yr); 25% stop +15.1%/yr
> (4/7 yrs); 7% stop +8.4%/yr but ~300 trades/yr; Bull's 12-1/6-1 blend leaned on 2020; a "catalyst shock"
> (3× volume up-move) signal and a 52-wk-high blend LOST to the equal-weight universe. Sections below
> (Catalyst Hierarchy, Entry Framework, Throughput) describe the retired checklist: keep them as
> context for judgment vetoes, not as gates.

> **2026-11-11 desktop 4-week review (no strategy change):** own book since the 10/16 rebuild +8.1% vs IWM +4.7%
> (+3.5 pts), mostly REPL (+98%) in the week to 10/30; daily-excess t +0.53. The ranking sorts the right way
> (5d top 8 − 26+ = +14.5% over 3 windows, t +1.15), but BUYs sit at the 30th–88th percentile of same-day
> random twins: indistinguishable from chance so far. Floor met at every close since 10/19. HC sector cap
> KEPT (research_log #8). Ledger now counts independent windows and distinct names, not rows.

> **2026-12-02 desktop review #2 (no strategy change):** own book since 10/16 +13.4% vs IWM +2.4% (**+11.0 pts**;
> since 11/11 +7.1 pts), 4 of 7 weeks ahead, daily-excess t +1.23; max DD −11.2% vs IWM −9.7%. Ranking sorts the
> right way only weakly (top 8 − 26+ +1.6% at 10d over 3 windows, t +0.42). BUYs vs random twins 67th–70th pct:
> inside chance. Vetoes help (−7.5% at 20d), exits help (−12.7%). Realized +$187, REPL +$338 of it. Fixes:
> weekly-cap counter now counts Rocket's "SYM BUY" headers (it read 0/5 with 2 bought); `price` handles several
> tickers; `trailing_stop` refuses < 25%; personal-information rule in CLAUDE.md.

> **2026-12-20 measurement change (no strategy change):** the gap vs IWM is now split into *market exposure*
> (beta) and *stock picks* by `agent_performance.py`, the snapshot rows and weekly_review STEP 2/5/8. Grade on picks.
> Rocket's lead is picks, not exposure: since 10/16 gap +10.57 pts = market −0.24 + **picks +10.81** (t +1.17,
> beta 1.18). Bull's apparent 11/11–12/02 improvement was beta 0.30 in a falling market, which is why this exists.


Last updated: 2026-10-10 (W41 review). **The binding constraint is still THROUGHPUT, specifically the
SUPPLY of dated catalysts inside $50M–$2B.** Satellites averaged 8.8% (W39), 21.0% (W40), **0.0% (W41)**.
2 entries in 29 sessions. Gate counterfactuals: 7/7 (W40) and 9/9 (W41) graded in-universe kills were flat-to-down (best +2.7%),
so the filters are NOT the leak. W41's real catalysts landed above $2B (PENG, NEOG, NLST, WOLF) or were pinned (PCRX).
Prior version (W34 era, incl. same-day vs second-day evidence, filter write-ups, SPY-era
attribution): `memory/archive/strategy_history.md`.

---

## Standing Meta-Problem — re-diagnosed 2026-09-26

| Constraint | Status |
|---|---|
| **Throughput (entries per week)** | 🔴 **Binding.** 1 entry in W36–W39, 1 in W40, **0 in W41** (funnel ~180 → 49 eligible → ~19 survivors → 0). Satellites avg 8.8% (W39), 21.0% (W40). Funnel W40: ~205 → 53 eligible → ~35 in universe → 8 live → 1 entry |
| **Satellite-floor design** | 🔴 **Unreachable unless 4/4 slots are full at the 15% cap** (3 × 15% = 45%). Escalated to Ben (W39 §6) |
| **Gate accretion** | 🔴 69 lessons, almost all new kills. File compressed 2026-09-26. New rule: a lesson must replace a check or state what it lets through |
| Stale-reference errors inside a session | 🟢 Rule 70 applied cleanly on AGEN (9/29). One stale stop quoted in a 10/01 ntfy |
| **Shape gates (rules 4/42)** | ✅ **W41: 9/9 graded in-universe kills flat-to-down (best +2.7%)** (ANGO −26%, RGP −25%). **7/7 W40 kills would have lost** (ACHV −10.5%, GLUE −12%, UNCY −7.3%, VNDA, CAPR, QTTB, LBRX) |
| Research / catalyst verification | ✅ Strong. SCHL 8-K save, PRME Gate A, PAAI falsification |
| Exit discipline | ✅ No discretionary errors since ETON (W34). 32a applied correctly to RARE |
| Performance measurement | 🔴 Hand-built chain is current through W41. **The snapshot's "Rocket vs IWM" includes Bull and went out in every daily ntfy (+6.6–7.3% vs a true +0.93%).** Escalated |
| Routine completion | 🟡 W41: 19/20 ran (10/05 close was lost to quota → fallback). The 10/08 and 10/09 closes wrote no session note, and 10/09 skipped the KOPN check. W40: all 20 ran. (W36–W38 reviews and two W39 sessions were lost to quota, [[launchd-quota-contention]]) |
| Instruments | 🟡 Scanner RelVol unusable (17g/64). No `sip` premarket data (66). Nasdaq calendar can invert beats (65) |

## Core Edge

Small caps ($50M–$2B, US-incorporated, not S&P 500) with a named, dated, primary-sourced
catalyst. Big funds can't trade these at scale, so individual catalysts produce outsized
moves. **At a ~$3.1k slice, a satellite is ~$465, so liquidity is never the practical
constraint.** Rocket's real constraint is finding enough names.

## Benchmark and attribution (IWM since 2026-09-17)

The core is IWM and the benchmark is IWM, so **the core contributes 0 excess by
construction.** Every basis point of "Rocket vs IWM" comes from satellites plus cash.

| Week | Book | IWM | Rocket vs IWM | Satellite % avg | Source of excess |
|---|---|---|---|---|---|
| W36 (8/31–9/04) | +0.10% | +0.09% | +0.01% | 0% | cash timing |
| W37 (9/08–9/11) | −2.26% | −2.41% | +0.15% | 0% | cash buffer in a down week |
| W38 (9/14–9/18) | −1.34% | −1.66% | +0.32% | 0% | 9/17 sale to cash before 9/18 drop |
| W39 (9/21–9/25) | −0.99% | −0.75% | −0.24% | 8.8% | RARE −0.38%, cash +0.14% |
| **W40 (9/28–10/02)** | **+0.27%** | **−0.16%** | **+0.43%** | **21.0%** | RARE +0.78%, AGEN ≈ −0.24%, idle cash ≈ −0.10% |
| **W41 (10/05–10/09)** | **−1.83%** | **−0.92%** | **−0.91%** | **0.0%** | RARE stop-out ≈ −0.88%, idle cash ≈ −0.04% |
| **W42 (10/12–10/16)** | **−2.75%** | **−3.05%** | **+0.30%** | **0.0%** | cash buffer only (`agent_performance.py` from here on) |
| **W43 (10/19–10/23)** | **+1.79%** | **+1.96%** | **−0.18%** | **56.8%** | satellites ≈ IWM (+1.72% vs +1.64% from entry); ~9% idle cash in an up week ≈ −0.18% |
| **W44 (10/26–10/30)** | **+7.32%** | **+1.30%** | **+6.02%** | **96.1%** | REPL ≈ +6.5 pts (earnings + 10-Q, $11.46 → $17.61). Rest of the book ≈ IWM. DK exit −2.6% |
| **W45 (11/02–11/06)** | **−3.02%** | **−2.03%** | **−0.99%** | **103.0%** | Thu 11/05 beta (book ≈ −7.1% vs IWM −4.6%). Realized −$55 (TXG, QMCO stops). REPL +$130 vs GTLB/CAKE/CDNA marks. 4/4 exits beat holding |
| **W46 (11/09–11/13)** | **+1.61%** | **+1.41%** | **+0.20%** | **103.2%** | Book ≈ IWM. 2 rank-decay swaps (CLDT +12% realized, PD −5%), no stops. AMPL/PBF ≈ +1% from entry |
| **W47 (11/16–11/20)** | **−5.80%** | **−7.54%** | **+1.74%** | **92.4%** | Risk-off week (VIX 19 → 36). Mon rotation paid: 4 exits −7.1% avg after sale vs 4 buys −2.0%. GTLB stop −$80. ~7.6% cash buffer ≈ +0.6 pts |
| **W48 (11/23–11/27)** | **+6.60%** | **+6.69%** | **−0.10%** | **86.5%** | Relief rally (VIX 36 → 24). Book = beta. PAYS exit +$27, then +10% after the sale (≈ −7 pts on that name). CDNA/IOVA still red from entry; CBRL +14%, APPN +8.5%. ~10% cash buffer ≈ −0.7 pts in a +6.7% week |
| **W49 (11/30–12/04)** | **+2.99%** | **+0.73%** | **+2.25%** | **94.3%** | Real excess in a flat tape. CBRL beat-and-raise (FY27 EBITDA +7.7% midpoint), AMPL +14% and ELF +11% from entry. NQ −2.6% Fri and the book held. CAKE exit +2.4 pts vs holding, INTA exit −5.4 pts. Realized −$16 |
| **W50 (12/07–12/11)** | **−5.40%** | **−4.55%** | **−0.85%** | **92.6%** | Rotation a wash; ATRC bought after its spike |
| **W51 (12/14–12/18)** | **+3.71%** | **+1.35%** | **+2.36%** | **93.7%** | RCEL, CDNA, ATRC |
| **W52 (12/21–12/24)** | **−0.69%** | **+0.47%** | **−1.16%** | **91.9%** | Market +0.06, picks −1.22. CDNA −$22, ATRC −$15, SBC −$12 vs RCEL +$18, APPN +$12. The 12/21 swap cost ≈ 0.9 pt |
| Since rebase 7/20 | +1.52% | −8.29% | **+9.82%** | | `agent_performance.py`, as of 12/24: market −0.38, picks +10.20 (t +1.09). Since 10/16: +9.35 = market −0.15, picks +9.50 (t +1.02) |

Pre-W36 attribution vs SPY (W30–W35) lives in `archive/strategy_history.md`. Stock picking
was +0.68% cumulative through W35, ≈ −0.24% in W39, ≈ +0.54% in W40 (RARE + AGEN).

## Catalyst Hierarchy (from real results)

1. **Earnings beat + guidance RAISED, sized as a %, day 2.** Still the only type with realized
   winners (OMER, ETON's entry). Source it from the **earnings calendar first**, then
   **confirm on the issuer's 8-K**, never on the calendar row (lesson 65).
2. **FDA/regulatory APPROVAL or clearance.** RARE (approval 9/17) is the only satellite
   adding excess right now. Never inside a PDUFA window.
2b. 🆕 **Clinical DATA readouts are not approvals.** W40: VNDA, CAPR, QTTB, GLUE all sold the
   data within a session (0/4). Day-2 only, default sell-the-news; needs a clean upper-half close.
3. Government contract / named funding: grade the **committed** dollars, not the headline (49a).
4. Unusual volume + breakout (next day). Treat the scanner as a name source only.
5. Short squeeze + catalyst.
6. Analyst initiation: must be a Buy, dated, and in-universe. W39: 6/6 failed the universe. W40:
   0/4 worked (KURA, LBRX no reaction; AGEN, ACHV reacted then failed).
7. 🚫 Beat without a raise, or with a sub-1% raise or a reaffirmation: disqualified (5/5a/5f).

## Entry Framework

- **Second-day is the default** (same-day 0-for-3, second-day 2-for-3). Gap >35% → day 2 only.
  Gap 20–35% → first 10-min base. 9:30–9:45 range >10% → defer.
- **Pre-commit gates as SHAPES** (close in the upper half of the range), not levels (42c).
  Validated 3× (IRD, ELMT, PRME).
- 🆕 **Rule 70: before any entry, name the prior SETTLED close and today's % against it,
  in the log line.** State where the breakout day was. If the catalyst's big up-day was
  yesterday and today is red, that's a day-2 fade: apply rule 2b/4 to it. It is not
  "a fresh high."
- **Stop fit uses max drawdown from the running high** (54c), not range ÷ trail.
- 🆕 **At the MEDIUM bar, a named dilution overhang is the tiebreaker against entry** (ITM
  warrants, live ATM, fresh resale S-3). AGEN (W40) lost on the overhang it had written down.
  Lets through: MEDIUM catalysts with clean structures, unchanged.
- **Late-catalyst decay:** a catalyst more than ~3 sessions old needs a fresh trigger (a new
  base plus a green day-of print), not just "the thesis is intact."

## Filters that earn their keep (full text in lessons archive)

Dilution first (8) · analyst ladder vs a dated consensus (11) · close-position-in-range (4) ·
median ADV (46) · issuer filing over any secondary source (57b/65) · 8-K Item number (57a).

## Throughput commitments (new 2026-09-26)

1. **The board has four sources every premarket, in this order:** earnings calendar
   (confirm on the 8-K), the **Alpaca news tape** (added W41; it surfaced KOPN and PCRX first),
   FDA/regulatory news, then screeners. The screeners have contributed 0 entries in 5 weeks.
   Intraday, check the news tape before a web search (a search missed the 2-hour-old PCRX deal 10/08).
2. **A kill must name ONE binding gate.** If a name fails only a soft gate, write the
   entry plan anyway and let market_open decide it on the tape. Soft gates are ladder
   headroom, short-float, and float size.
3. **New lessons must replace a check or say what they let through** (W39 §6). Tool-defect
   notes go in the instruments section, not the trading rules.
4. **Track the funnel weekly: names screened → survivors → entries.** A week with zero
   survivors needs a check on the sourcing, as well as a write-up.

## Open questions / escalations (awaiting Ben)

- ✅ **Satellite floor arithmetic — PARTLY DECIDED 2026-10-06:** Ben chose to lift the IWM cap (idle money
  sits in IWM, not cash). The 50% floor and per-slot 15% cap are UNCHANGED; still open: whether to raise
  the per-slot cap (~25%) or lower the floor. 50% needs all four slots full at max size.
  **RULED 2026-10-06 (Ben delegated the call): leave both UNCHANGED.** The last two satellite entries both
  stopped out (−4.4%, −2.5%) — no proven edge to size up, and a lower floor just removes the pressure to
  search. Revisit after ≥8 closed satellite trades. The lever that matters is more *qualified catalysts*.
- **Rebalance basis, slice vs book** (lesson 44). Now binding: IWM fills to the 90% line.
- **$2B ceiling vs +25% ladder** (lesson 13). It blocks CNXC and PRGS for W40 by construction.
- **Midday flat "−5% = cut" vs stop distance** (lesson 67). RARE tally favors 32a by ≈$31.
- **Premarket liquidity check needs `sip` data** (lesson 66). Without it the check is aspirational.

## Rules under observation

- 🧪 **TESTING (W43, from DK −6.0%): a refiner is short its own input.** DK was bought on "Brent ~$109 = margins" and fell while
  Brent rose ≈109 → 117. For refiners, airlines and chemicals, a crude spike squeezes the crack spread unless product prices
  lead. Hypothesis: a commodity-*consumer* name in the ranking should get a judgment VETO when the stated thesis is "the
  commodity is up". Log matching cases as VETOs ("commodity input, not output"); promote only if the ledger confirms (n ≥ 10).
- 🧪 **Ledger W43 (n tiny, no change):** 5d top-8 +0.16% (8) vs 9–25 +2.22% (17) vs 26+ +1.40% (623); BUY +1.02% (5) vs VETO +1.10% (4).
- 🧪 **Ledger W44 (no change):** Signal 5d top 8 +7.43% (48) > 9–25 +2.60% (102) > 26+ −0.07% (3991); 10d +9.59% (8) > +4.46% (17) > +0.66% (621). It is monotone, but 20d n = 0.
  Judgment 5d BUY +0.76% (8) vs **VETO +4.72% (11)**. By category: HC sector cap n=6, non-US HQ 2, take-private 1, earnings 1, Tech cap 1. No category reaches n ≥ 10.
  **Next test: the HC sector cap.** The HC names it blocked (OABI, SDGR, XGN, CDNA, TWST) ran. If HC-cap VETOs beat the BUYs with n ≥ 10 at 10d/20d, escalate to Ben:
  the sector limit is a Hard Guardrail, so loosening it is his call.
- 🧪 **Ledger W45 (no change):** Signal 5d top 8 +3.71% (88) > 9–25 +0.46% (187) > 26+ −0.20% (7579); 10d +8.45% (48) > +0.48% (102) > −0.48% (3968). Still monotone; 20d n = 0.
  Judgment 5d BUY −0.33% (12) vs VETO +4.02% (18); 10d BUY +4.31% (8) > VETO +1.16% (11). **HC-cap VETOs: 5d +7.79% (n=11, 6 distinct names), 10d +2.59% (6).**
  It is the first category at n ≥ 10, but the observations overlap, it reverses at 10d, and the sector cap is a Hard Guardrail. **Escalated to Ben (research_log #8). No change.**
  EXIT 5d −7.90% (4): exits are dodging losses.
- 🧪 **Ledger W46 (no change; scorecard now counts windows `w` and distinct names):** Signal 5d top 8 +1.95% / 9–25 −1.10% / 26+ −0.03% (w=4); top8−26+ +1.98%, **t +0.49**.
  10d +2.57% / −0.36% / +0.24% (w=2). 20d +10.05% / −9.08% / +0.04% (w=1). Bar: ≥ 6 non-overlapping 20d windows and |t| ≥ 2. **Not met.**
  Judgment: BUY 5d −0.26% (15 names), 10d −0.09% (12), **20d +12.59% (5)**; VETO +1.28% (15), −0.34% (11), +4.99% (4). EXIT 5d −4.63% (6), 10d −13.39% (4).
  Random twins: BUY 5d 48th pct, 10d 52nd, **20d 97th (n=5)**. That is the first reading above the 95th, but it is 5 names and mostly REPL. Not evidence until n ≥ 10.
- 🧪 **Ledger W47 (no change):** Signal 5d top 8 +1.63% / 9–25 −0.36% / 26+ +0.09% (w=5); top8−26+ +1.54%, **t +0.49**. 10d w=2, 20d w=1. **Bar not met** (≥ 6 non-overlapping 20d windows, |t| ≥ 2).
  Judgment: BUY 5d +0.67% (19 names), 10d −0.14% (15), **20d +4.39% (8)**; VETO +0.69% (16), −0.92% (15), **20d −6.97% (10 names)**. EXIT 5d −4.02% (10), 10d −8.12% (6): exits keep dodging losses.
  Random twins: BUY 5d 56th pct, 10d 51st, 20d 82nd (n=8). Down from 97th last week as REPL rolled out: **indistinguishable from chance.** VETO 20d is now at 10 names and *below* BUY, so the vetoes are helping, with no case to loosen anything. HC-cap category alone is still < 10 names at 20d.
- 🧪 **Ledger W48 (no change):** Signal is **identical to W47**: 5d top 8 +1.63% / 9–25 −0.36% / 26+ +0.09% (w=5); top8−26+ +1.54%, **t +0.49**. 10d w=2, 20d w=1. No new non-overlapping window closed in a 4-day week. **Bar not met.**
  Judgment: BUY 5d +0.96% (20 names), 10d −0.14% (15), **20d +1.94% (9)**; VETO +0.50% (17), −0.92% (15), **20d −6.97% (10)**. EXIT 5d −4.02% (10), 10d −8.12% (6), 20d −12.32% (1).
  Random twins: BUY 5d 64th pct, 10d 51st, **20d 70th (n=9)**. Indistinguishable from chance. Vetoes are still helping (VETO 20d < BUY at 10 names), so there is no case to loosen.
  🧪 **TESTING (W48): edge-of-band churn.** INTA was bought at rank 10 and was at 77 five sessions later. PAYS was sold at 29 and then ran +10% vs IWM +3%. Watch whether EXITs of names held < 10 sessions beat IWM after the sale. If they do over ≥ 10 distinct names at 20d, consider a wider exit rank for young holdings. **No change now.**
- 🧪 **Ledger W49 (no change):** Signal 5d top 8 +1.25% / 9–25 −0.33% / 26+ −0.03% (w=6); top8−26+ +1.28%, **t +0.49**. 10d w=3 (t +0.42), 20d w=1. **Bar not met.**
  Judgment: BUY 5d +0.77% (22 names), 10d +1.82%, **20d +0.61% (13)**; VETO 20d **−8.25% (12 names)**; EXIT 10d −4.99% (10), 20d −12.69% (4). Twins: 5d 64th, 10d 75th, **20d 61st (n=13)**: chance.
  Vetoes keep helping (VETO < BUY at ≥ 10 names), so there is nothing to loosen. Edge-of-band churn tally: INTA (+5.4 pts vs IWM after its 5-session hold) and PAYS (+7). 2 names against the early exit; bar ≥ 10. **No change.**
- 🧪 **Ledger W50 (no change):** Signal 5d top 8 +1.60% / 9–25 +0.16% / 26+ +0.13% (w=7); top8−26+ +1.47%, **t +0.67**. 10d w=3 (t +0.42), 20d w=1. **Bar not met.**
  Judgment: BUY 5d +0.73% (25 names), 10d +1.51%, **20d +1.13% (15)**; VETO 20d **−6.17% (15)**; EXIT 10d −2.59% (13), 20d −6.04% (6). Twins: 5d 66th, 10d 70th, **20d 67th (n=15)**: chance.
  Vetoes keep helping (VETO < BUY at ≥ 10 names), so there is nothing to loosen. Edge-of-band churn tally (exits held < 10 sessions) stays at 2 (INTA, PAYS). APPN is a near miss: held 11 sessions, sold at rank 42 on 12/07, back at 13 by 12/11 and re-bought 12/14. **No change.**
  🧪 **TESTING (W50): buying the session after a spike.** ATRC was ranked #4 on a +23.9% Friday (Edwards paused a rival device) and bought Monday at $63.68. It closed the week at $59.12. Hypothesis: picks whose last settled bar moved ≥ +15% underperform over the next 10 days. Tally: 1 name; bar ≥ 10 distinct names at 10d/20d. Until then, the premarket names the cause of any ±15% bar on the card (advisory). **No change to selection.**
- 🧪 **Ledger W51 (no change):** Signal 5d top 8 +1.74% / 9–25 +0.06% / 26+ +0.16% (w=8); top8−26+ +1.57%, **t +0.82**. 10d w=4 (+2.34%, t +0.82). 20d w=2 (+6.44%, t needs ≥ 3 windows). **Bar (≥ 6 windows at 20d, |t| ≥ 2) not met.**
  Judgment: BUY 5d +0.75% (26 names), 10d +1.87%, **20d +3.43% (20)**; VETO 20d **−5.50% (17)**; EXIT 10d −1.52% (16), 20d −3.41% (10). Twins: 5d 59th, 10d 81st, **20d 84th (n=20)**: still inside 5th–95th, so chance.
  Vetoes keep helping (VETO < BUY at ≥ 10 names), so there is nothing to loosen. The W51 rotation helped: the CBRL/ELF exits fell −3.7% avg after sale vs the APPN/MTW buys −0.8%. Edge-of-band churn: **MTW joins the tally as a pending case** (bought at rank 24 on 12/14, rank 82 five sessions later; exits Mon 12/21 at +1.9%). The tally is now 3 (INTA, PAYS, MTW pending), against a bar of ≥ 10. ATRC spike tally: still 1 (ATRC is +6.6% this week, $63.09 vs the $63.68 entry). **No change.**
- 🧪 **Ledger W52 (no change):** Signal 5d top 8 +1.65% / 9–25 +0.03% / 26+ +0.08% (w=9); top8−26+ +1.57%, **t +0.92**. 10d w=4 (+2.34%, t +0.83). 20d w=2 (+6.44%). **Bar (≥ 6 windows at 20d, |t| ≥ 2) not met.**
  Judgment: BUY 5d +0.75%, 10d +1.87%, **20d +2.77% (21)**; VETO 20d **−6.28% (16)**; EXIT 10d −1.52% (16), **20d +2.75% (11)**. Twins: 5d 59th, 10d 81st, **20d 82nd (n=21)**: chance.
  **Medians tell a weaker story:** 20d median BUY −6.4%, VETO −3.9%, EXIT +0.7%. The BUY mean rests on REPL (+99%) and PAYS (+43%), so "vetoes help" holds on the mean only.
  **EXIT 20d turned positive on one name.** PAYS is +64% vs IWM since its sale; without it the other ten average −3.4%, and the median of all 11 is +0.7%. No case to widen the exit rank.
  Edge-of-band churn: **INTA has reversed** (+2.7% at 5d, −5.6% at 10d), so it no longer counts against the early exit. PAYS does (+64% at 20d). MTW is pending (+4% in its first 4 sessions after the sale). Bar ≥ 10 names at 20d.
  UTZ (a VETO) has dropped out of the price feed, which is why VETO 20d shows 16 observations, down from 17. Part of this week's move in that cell is that lost row.
  🧪 **TESTING (W52): replacements bought at rank > 25.** Tally: SBC (−3.4% in 4 sessions, then ineligible); ANF pending. Bar ≥ 10 names at 20d. Conflict escalated (research_log #9). **No change.**
- ✅ **Ruled W44: the cap gate is entry-only.** CLAUDE.md's exits are stop / thesis break / rank >25 / below 200d. Selling the #1 name for growing past $10B would sell a winner for winning. (TXG drifted back to $9.1B anyway.)

- 32a: RARE held 9/25, 9/28, 9/29 with the stop <2% away; recovered to +0.9%. First data point positive.
- Rule 70: applied cleanly on AGEN 9/29.
- Screeners: `unusual_volume` surfaced the W40's two biggest movers (NNBR, FEAM) at midday 10/02 —
  useful as a name source for next-day plans. `breakouts` Finviz query working again 10/03.
- Late-catalyst decay: new; test on the next FDA name.
- 🆕 **7% trail on approval names:** RARE was stopped at $14.42 on 10/05 (intraday dip) and closed $15.49 by 10/09.
  Tally: 1 stop-out that later reclaimed entry. Don't change on one outcome (35). Check the 5-min MDD stop fit (37) on
  the next approval entry before sizing.
- 🆕 **The $2B ceiling's cost, measured (escalation 13):** W41's cap-blocked catalysts went PENG +18%, WOLF and NEOG
  faded their AH pops, NLST unread. That is 1 winner in 3 read, so no case yet for moving the ceiling.
