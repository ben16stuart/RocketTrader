# Rocket Trade Log

Append-only record of all Rocket trades. Never delete entries.

---

## 2026-12-24 — NO TRADE (market_close, 1pm ET early close) — 8 held overnight, no fills, no rebalance

- Run after the bell. No orders closed today; all 8 25% trailing stops open (GTC). No satellite closed: price alone is the stop's job.
- Satellites 91.4% (floor met), no IWM (target_core <= 0), cash 8.6%.
- Own book +0.59% (+$17) vs IWM +0.42% (snapshot/agent_performance). Since 7/20 +1.73% vs IWM -8.35% (+10.08 pts; picks +10.48, t +1.12).

---

## 2026-10-10 — WEEK 41 SUMMARY (weekly review) — 0 satellites opened, 1 closed (RARE stop), 0/1 win rate

- **Fills this week:** RARE SELL 31 @ $14.42 (10/05, trailing stop) = **−$20.46 / −4.4% / −0.63R** (planned risk $32.72).
  IWM CORE BUY 4.5017 @ $282.3767 (10/06, Ben-ordered sweep under the uncapped-IWM rule; core, not counted). New satellite positions **0/5**.
- **Book 10/02 → 10/09 (23a):** $2,979.36 → **$2,924.96 (−$54.40 / −1.83%)** vs IWM −0.92% (281.52 → 278.94) → **−0.91%**.
  Cash chain: $966.33 + $447.02 − $1,271.18 = **$142.17**. IWM raw qty 9.9763 (`/v2/positions`).
- **Since rebase 7/20 (base $3,035.65):** book −3.65% vs IWM −4.57% (292.31 → 278.94) → **+0.93%**. (The snapshot's +6.85% includes Bull; lesson 23.)
- Open: IWM 9.9763 sh (core, no stop). No satellites.

---

## 2026-10-06 — CORE REBALANCE, IWM BUY (manual, ordered by Ben via the desktop session, Tuesday, Week 41 day 2) — FIRST BUY UNDER THE UNCAPPED IWM RULE

- **4.5017 sh @ $282.3767** (market order, filled 10:23 ET; order id 852472fb). Fractional, no stop (core carries none).
- Pre-trade IWM 5.4746 sh = $1,545.92 (49.4% of slice); post-trade ~9.9763 sh ≈ $2,817 (90% of the $3,130 slice).
- **Why:** Ben lifted the 50% IWM cap this morning (CLAUDE.md rule 2, commit 666fc61). With 0% satellites, ~50% of the slice was idle cash — an unintended bet that small caps fall. The sweep brings Rocket to the 90% invested line, leaving the 10% buffer.
- Placed intraday rather than waiting for `market_close` because yesterday's close hit the Claude session limit and the no-LLM fallback places no orders, so the rebalance could have slipped a day. This is a one-time policy transition, not a precedent for intraday rebalancing.
- Satellite floor is **still breached (0% vs 50%)** — this changes where the idle money sits, not the research obligation. Pooled cash after ≈ $599, covering Rocket's ~$313 buffer and Bull's.

## 2026-10-05 — RARE SELL (trailing stop fill, detected at midday, Monday, Week 41 day 1)

- 31 sh @ $14.42 (trailing_stop order filled 14:26:48 UTC = 10:26 ET; stop $14.4336, HWM $15.52, 7%). Entry 9/23 $15.08 → **−$20.46 / −4.4%**. Held 8 sessions.
- Fired after market_open's 13:45 UTC snapshot (RARE $14.96 then). Prior settled close $15.22. Live RARE at midday $14.57, so holding to now would have been +$4.65 better than the fill (intraday dip below the stop, partial recovery). Stop worked as designed (32a: no override).
- Catalyst (9/17 FDA approval of Fayuvi) not invalidated; no negative news found (only old Pomerantz ad, rule 62). Price-action exit, no re-entry (needs a fresh dated catalyst).
- Proceeds → pooled cash (book cash ≈ $966.33 + $447.02 = $1,413.35). Satellites now 0% vs 50% floor; IWM ≈49.7%. Research gap, not a bearish call. Rebalance decision deferred to market_close (rule 7). Weekly count 1/5 (W41: 0 new buys).

---

## 2026-10-03 — WEEK 40 SUMMARY (weekly review) — 1 satellite opened and closed, 0/1 win rate

- **Fills this week:** AGEN BUY 47 @ $9.81 (9/29), AGEN SELL 47 @ $9.56 (10/01, trailing stop) = **−$11.75 / −0.36R**. New positions 1/5.
- **Book 9/25 → 10/02 (23a):** $2,971.25 → **$2,979.36 (+$8.11 / +0.27%)** vs IWM −0.16% (281.97 → 281.52) → **+0.43%**.
  Cash chain: $978.08 − $461.07 + $449.32 = **$966.33**.
- **Since rebase 7/20:** book −1.85% vs IWM −3.69% → **+1.84%**.
- Open: IWM 5.4746 sh (core, no stop), RARE 31 sh (stop $14.4336, HWM $15.52).

---

## 2026-10-01 — NO TRADE (market_close, Thursday, Week 40 day 4) — RARE held overnight, core in band, satellite floor breached 9th consecutive close (14.8%)

- No new fills (AGEN stop fill below was already logged at midday). RARE 31 sh @ $14.78 (−2.0% from entry, −1.66% today); live stop $14.4336 (HWM $15.52, 7%) = 2.4% clear. Close-rule legs both met, but FDA-approval thesis (Fayuvi/UX111) is multi-day and intact; same HOLD as 9/23, 9/25, 9/30 (rule 32a).
- Core check (raw IWM 5.4746 sh, $278.97, $1,527.25): slice $3,085.49, satellites $458.18, target_core = min($2,318.76, $1,542.75) = $1,542.75; IWM −$15.50 / −0.5% of slice, inside the 3% band. No trade, no stop on IWM.
- Satellites 14.8% < 50% (RARE only). Cash above buffer ≈ $1,100 (≈35.7% of slice), no bearish thesis; research gap, not a market call. Rule 8 MEDIUM bar remains active.
- Stats: book −$1.86 (−0.06% of slice) vs IWM +0.39% (core +$5.89, RARE −$7.75). Since-start Rocket-vs-IWM not recomputed (W36–W40 chain owed; snapshot figure mixes Bull, lesson 23). Weekly count 1/5 (AGEN buy 9/29; snapshot's "0/5" is the known-broken counter).
- ntfy confirmed sent. Its text quoted RARE's stop as ~$14.06 (stale 9/25 figure); correct live stop is $14.4336.

---

## 2026-10-01 — AGEN SELL (trailing stop fill, detected at midday, Thursday, Week 40 day 4)

- 47 sh @ $9.56 (trailing_stop order filled 13:49:20 UTC = 9:49 ET, stop $9.5883, HWM $10.31). Entry 9/29 $9.81 → **−$11.75 / −2.5%**.
- Fired 4 min after market_open's 9:45 snapshot (AGEN $9.71 then). Prior settled close $9.93; live AGEN at midday $9.03 (−9.1% vs close), so the stop saved ~$25 vs holding. Stop worked as designed.
- Catalyst (Rodman initiation) was day-2 entry on a PIPE/warrant-overhang name; thesis broke on the price action, no news (IGCS data 10/1–3 pending, no negative headline). No re-entry: day-1 collapse below the base.
- Proceeds → pooled cash. Satellites now RARE only ≈15% of slice vs 50% floor; IWM 49.4%. Floor gap is a research gap, not a bearish call. Rebalance/IWM decision deferred to market_close (rule 7). Weekly count stays 1/5.

---

## 2026-09-30 — NO TRADE (market_close, Wednesday, Week 40 day 3) — AGEN + RARE held overnight, core in band, satellite floor breached 8th consecutive close (30.3%)

- No fills. AGEN $9.99 (+1.8% from entry, +0.91% today), RARE $15.06 (-0.1% from entry, -1.66% today); both multi-day catalysts intact, trailing stops live. HOLD both.
- Core check: slice $3,091.68, satellites $936.39, target_core = min($1,846.12, $1,545.84) = $1,545.84; IWM $1,523 = -$22.86 / -0.7% of slice, inside 3% band. No trade.
- Stats: book -$8.05 (-0.26% of slice) vs IWM -0.29%. Weekly count 1/5.

---

## 2026-09-29 — AGEN BUY (market_open, Tuesday, Week 40 day 2)
- Shares: 47 @ $9.81 (market order 9:50 ET, filled ~13:50 UTC; order a8b0c54a…)
- **Prior settled close $9.435 (9/28); entry is +4.0% vs it** (rule 70). Open $9.66 (+2.4%),
  9:30–9:45 range $9.655–$10.03 = 3.9% (2a pass); 9:45–9:50 bar $9.795–$9.85 closed $9.84,
  upper half (2b pass). Under the $10.37 no-chase ceiling; never lost $9.43.
- Catalyst: Rodman & Renshaw initiation Buy/PT $19 (9/28). Day-1 close +10.4% at 77% of range on 3.6× median volume; this is the day-2 entry.
- Stop: 7% trailing (trailing_stop order placed, status new) ≈ $9.12 at fill
- Target: 1st $11.28 (+15%), 2nd $12.26 (+25%)
- Thesis: Day-2 continuation after a strong-close initiation with a 15.2% short float. Bear case is PIPE/warrant supply overhang (~55M warrants deep ITM); MEDIUM conviction under rule 8.
- Size: 15% cap bound (risk-based 67 sh, cap 47). ~$461 = 14.9% of slice. Book cash ≈ $978 → ≈ $517.
- Satellites after fill: RARE + AGEN ≈ 29% of slice vs 50% floor (still breached). Weekly count 1/5.

---

## 2026-09-26 — WEEK 39 SUMMARY (weekly review) — 1 satellite opened, 0 closed, book cash corrected

- **Fills this week:** RARE BUY 31 @ $15.08 (9/23). No sells. Weekly count 1/5.
- **Book 9/18 → 9/25:** $3,000.89 → $2,971.25 (**−$29.64 / −0.99%**) vs IWM −0.75% → **−0.24%**.
- 🔧 **Cash-chain correction (lesson 23a):** $300.90 (W35) − $108.89 (8/31 IWM buy) = $192.01,
  + $1,253.55 (9/17 IWM sale) = **$1,445.56**, − $467.48 (RARE) = **$978.08**. The 9/17 entry's
  "book cash ≈$1,563" is superseded. The W35 $0.81 residual is still carried.
- Open: IWM 5.4746 sh (core), RARE 31 sh (stop $14.0616).

---

## 2026-09-25 — NO TRADE (market_close, Friday, Week 39 day 6) — RARE held overnight, core in band, satellite floor breached 5th consecutive `market_close` session (14.4%), PRME CLOSED on Gate A

**Step 1 — startup.** `portfolio_snapshot.py` synced clean: shared account **$10,372.88**,
Rocket slice **$3,111.86**, cash $1,435.34 (pooled with Bull), market open through the close.
Reconciliation balanced — Rocket's core IWM 5.4746 sh ($1,544.30), Rocket's satellite RARE 31
sh ($449.66), Bull's SPY 9 sh.

**Step 2 — RARE position review.** 31 sh @ $15.08 entry, live **$14.505** (raw API, confirmed
via `GET /v2/positions/RARE`): **−1.79% today** (lastday $14.77 → $14.505), **−3.81% from
entry.** Live trailing stop confirmed via `GET /v2/orders`: **stop $14.0616, HWM $15.12, trail
7%** — current price is **3.1% clear of the stop**, more room than midday's 1.5% read (lesson
67). CLAUDE.md's close-rule criterion ("down on the day AND below entry → strongly consider
closing") is technically met on both legs, same as it has been most sessions since entry. Web
search for fresh Ultragenyx news found **no negative news, no halt** — only continued analyst
support (Evercore ISI $18 PT 9/21, Barclays $35 PT 9/21, both far above spot) and the standing
FDA approval catalyst (9/17, Fayuvi/UX111), which remains an explicit multi-day breakout
thesis per CLAUDE.md's "hold overnight" exception, not a one-day pop needing daily
reconfirmation. Consistent with the 9/23 `market_close` and today's `midday` precedent at
similar or worse intraday reads. **HOLD**, stop unchanged at $14.0616.

**🚨 Pre-committed gate grading — PRME (Prime Medicine), carried from 9/24 premarket as a
day-2 Monday 9/28 candidate contingent on Gates A–D.** Gate A (`market_close`-graded, per
42d): 9/25 5-min bars (IEX) show the session opened at its high ($3.42), sold off all day to a
low of $2.875, and settled at $2.905 — **5.5% of the day's own range up from the low**, far
below the required upper-half close. **Gate A FAILS → PRME CLOSED, not deferred.** Gate B
(dilution) checked anyway: no EDGAR filings of any kind since before 9/20 — clean, but moot.
Gate C (forecast calibration): predicted 9/25 range 19.2% vs actual 17.75% (close); predicted
MDD-from-high ≈11.5% vs actual **15.94%** — worse than predicted, matching the premarket
stop-fit table's historical worst case almost exactly. The pre-committed shape gate worked
exactly as designed — full detail and lesson 68 in `research_log.md`/`lessons_learned.md`.
**No entry taken; PRME removed from the active board.**

**Step 2.5 — core rebalance check** (raw qty IWM **5.4746 sh**, confirmed live via
`GET /v2/positions/IWM`, price $282.085, value $1,544.30; RARE raw qty 31, value $449.66):
- Shared account **$10,372.88** × 30% = slice **$3,111.86**, satellite value $449.66, 10%
  buffer $311.19 → old-formula target $2,351.01. New cap: slice × 50% = **$1,555.93**.
  `target_core = min(2351.01, 1555.93) = $1,555.93`.
- Current IWM $1,544.30 vs target $1,555.93 = **−$11.63 / −0.37% of slice — well within the
  3% band ($93.36).** HOLD, no trade.

**🚨 Satellite floor check — 5th consecutive actual `market_close` session below floor.**
Satellite % = $449.66 / $3,111.86 = **14.4% < 50%.** Sequence of real `market_close` sessions:
9/17 (1st, 0%), 9/21 (2nd, 0%), 9/22 (3rd, 0%), 9/23 (4th, 14.9%), 9/25 (5th, 14.4% — no
`market_close` ran 9/24, per lesson 58 an absent session doesn't count). Rule 8's
MEDIUM-conviction bar has been active since the 9/21 breach; CLAUDE.md defines no escalation
past "2 consecutive." **Not a bearish cash call** — cash above the 10% buffer (~35.9% of
slice, ≈$1,118) is the mechanical result of IWM already at its 50% cap with only one satellite
slot filled, the intended, visible discomfort CLAUDE.md describes. With PRME now closed, the
board that would have closed part of the gap is gone — logged as lesson 69, and the research
gap (3+ more qualifying satellites needed) carries into tomorrow's `premarket` unchanged.

**Step 3**: No new fills today. RARE (9/23) and the IWM core already reflect the only live
positions; nothing to add.

**Step 4 — Daily stats** (`position_table.py`): IWM **+0.12% / +$1.86** today (core), RARE
**−1.79% / −$8.21** today (satellite) → Rocket book total **−$6.35** today = **−0.20% of
slice**. IWM benchmark today (`market_data.py benchmark-today`): **+0.14%** — Rocket's book
trailed the benchmark by ~0.34%, entirely RARE's intraday drag on an otherwise flat core day.
IWM since 2026-07-20 rebase (`market_data.py benchmark 2026-07-20`): **−3.26%**. All-time on
IWM entry: −5.22% / −$85.04 (entered $297.53). All-time on RARE: −3.81% / −$17.82 (entered
9/23, $15.08).
- Since-rebase Rocket-vs-IWM figure **not recomputed here** — stands at the stale 8/28 W35
  chain (Rocket vs SPY −2.51%, grade C), still measured against the pre-switch benchmark.
  W36–W39 all remain outstanding — four owed now — per the lesson 23a discipline; do not cite
  `portfolio_snapshot.py`'s own since-rebase figure (+5.87% as of this morning's sync) as
  authoritative, per lesson 23 (it mixes Bull's P&L).
- Weekly count: **1/5** — Week 39's RARE buy (9/23) remains the only new satellite this week;
  satellite floor still breached (14.4% < 50%), and PRME's closure removes the one live
  candidate that would have helped.

**Notification**: see below for `ntfy_notify.py` confirmation.

---

## 2026-09-23 — RARE BUY (market_open, Wednesday, Week 39 day 4)

- **Shares**: 31 @ $15.08 avg fill
- **Catalyst**: First-ever FDA full approval of Fayuvi (UX111) gene therapy for pediatric
  Sanfilippo syndrome Type A, announced 2026-09-17 (primary-sourced, dated). Same-day PT
  raises: Citi $32 (Buy), Morgan Stanley $20 (Equal-Weight) — both above current price.
- **Stop**: 7% trailing, live at $14.00 (HWM $15.055)
- **Target**: 1st 1/3 at +15% ≈ $17.34, 2nd 1/3 at +25% ≈ $18.85, final 1/3 rides to stop
- **Thesis**: Breakout-from-a-short-base on top of a durable FDA catalyst — 3 sessions
  tightly based ($14.51–$14.65) then a fresh breakout to a weekly high on real regular-hours
  volume (278k by 9:45, ~1.07x expected pace — confirms genuine trading, not a premarket
  quote artifact per lesson 59). MEDIUM conviction (rule 8 MEDIUM bar, active since 9/21
  breach) — entry timing doesn't cleanly fit a pre-defined gap-size rule, though the catalyst
  itself is rung-1 quality (dated FDA approval + two same-day analyst PT raises above spot).
- **Closes the satellite-floor breach**: satellites were 0.0% for 4 consecutive sessions
  (9/17, 9/21, 9/22, and today's premarket) — this trade seeds the floor.
- **Risk / what kills it**: (1) move is 6 sessions old — if $14.51–$14.65 base fails to hold
  on any pullback, the setup is exhausted; (2) float (80.4M sh) is not low, capping squeeze
  upside despite ~18% short interest; (3) biotech binary risk on any adverse post-approval
  news (label restriction, manufacturing, etc.) not currently flagged.

## 2026-09-23 — NO TRADE (market_close, Wednesday, Week 39 day 4) — RARE held overnight, core in band, satellite floor breached 4th consecutive `market_close` session (14.9%)

**Step 2 — position review.** RARE (31 sh @ $15.08, day-1 hold) reviewed against the
close-rule criteria: currently $14.895, -1.23% from entry, -4.61% on the day (lastday
$15.615 → $14.895) but nowhere near the 7% trailing stop ($14.00, HWM $15.055 —
current price is still ~6.5% above the stop). The FDA-approval catalyst (UX111/Fayuvi)
is an explicit multi-day breakout thesis, not a one-day news pop — CLAUDE.md's "hold
overnight" exception ("catalyst is multi-day... multi-session breakout") applies
directly. Midday already reached the same HOLD conclusion after clearing a Pomerantz
law-firm alert as stale noise unrelated to the entry catalyst (lesson 62). **HOLD**,
stop unchanged at $14.00.

**Step 2.5 — core rebalance check** (raw qty IWM **5.4746 sh** confirmed live via
`GET /v2/positions/IWM`, price $282.045, value $1,544.08; RARE raw qty 31, value
$461.75):
- Shared account **$10,347.21** × 30% = slice **$3,104.16**, satellite value $461.75,
  10% buffer $310.42 → old-formula target $2,331.99. New cap: slice × 50% =
  **$1,552.08**. `target_core = min(2331.99, 1552.08) = $1,552.08`.
- Current IWM $1,544.08 vs target $1,552.08 = **-$8.00 / -0.26% of slice — well within
  the 3% band ($93.12).** HOLD, no trade.

**🚨 Satellite floor check — 4th consecutive actual `market_close` session below
floor.** Satellite % = $461.75 / $3,104.16 = **14.9% < 50%**. Sequence: 9/17 (1st,
0%), 9/21 (2nd, 0%), 9/22 (3rd, 0%), 9/23 (4th, 14.9% — this morning's RARE buy closed
part of the gap but one satellite at the 15% position cap cannot clear a 50% floor
alone). CLAUDE.md defines no escalation past "2 consecutive" (fired 9/21, MEDIUM bar
active since and unchanged by today's entry). Logged as lesson 63. **Not a bearish
cash call** — cash above the 10% buffer (~35% of slice) is the mechanical result of
IWM already at its 50% cap with only 1/4 satellite slots filled, the intended,
visible discomfort CLAUDE.md describes.

**Step 3**: No new fills today beyond this morning's RARE buy (already logged in the
9/23 `market_open` entry above). Nothing to add.

**Step 4 — Daily stats** (`position_table.py`): IWM **-1.82% / -$28.58** today (core),
RARE **-1.39% / -$6.51** today (satellite, day 1) → Rocket book total **-$35.09**
today = **-1.13% of slice**. IWM benchmark today (`market_data.py benchmark-today`):
**-1.80%** — Rocket's book roughly tracked the benchmark today, satellite drag
smaller than core drag. All-time on IWM entry: -5.2% / -$84.79 (entered $297.53).
All-time on RARE: -1.23% / -$5.74 (entered today, $15.08).
- Since-rebase figure **not recomputed here** — stands at the stale 8/28 W35 chain
  (Rocket vs SPY -2.51%, grade C), still measured against the pre-switch benchmark.
  W36 (due 9/04), W37 (due 9/11), W38 (due 9/18) all remain outstanding — three owed
  — per the lesson 23a discipline; `weekly_review` now runs Saturday mornings, next
  due 2026-09-26.
- Weekly count: **1/5** — Week 39's RARE buy is the only new satellite this week;
  satellite floor still breached (14.9% < 50%).

---

## 2026-09-22 — NO TRADE (market_close, Tuesday, Week 39 day 2) — core in band, satellite floor breached 3rd consecutive `market_close` session

**No fills today.** No satellite positions to review (0/4, unchanged since the 8/26 OMER
stop-out) — Step 2 has no rows. Premarket ran at rule 8's MEDIUM-conviction bar (active
since the 9/21 breach) and found the entire `top_movers` board was fabricated — 8-for-8
arithmetically self-consistent but 6 of 8 rows had ZERO real premarket trades (new lesson
59). The one live candidate, **MLKN** (Q1 FY27, BMO today), closed clean at `market_open`
on Gate A — guide **cut**, not raised, worse than a reaffirmation. Widened screens at
`market_open` (MAZE, VFF, FOSL) and `midday` (GRML, EAF, SVIA, CYPH) all killed on named
gates — no dated catalyst, thin insider buy, extension/shell-domicile (new lesson 60), or
reconfirmed standing kills. Full detail in `research_log.md`/`session_notes.md`.

**Core rebalance check** (raw qty **5.4746 sh**, confirmed live via `GET /v2/positions/IWM`,
price **$287.16**, market value **$1,572.09**):
- Shared account **$10,438.03** × 30% = slice **$3,131.41**, satellite value $0, 10%
  buffer $313.14 → old-formula target $2,818.27. New cap: slice × 50% = **$1,565.70**.
  `target_core = min(2818.27, 1565.70) = $1,565.70`.
- Current IWM value $1,572.09 vs target $1,565.70 = **+$6.39 / +0.20% of slice — well
  within the 3% band ($93.94).** HOLD, no trade.

**🚨 Satellite floor check — 3rd consecutive actual `market_close` session at 0%.**
Sequence of real `market_close` sessions logging the breach: 9/17 (1st), 9/21 (2nd), 9/22
(3rd) — no `market_close` ran 9/18 (lesson 58). Rule 8's MEDIUM-conviction bar was already
active for all three of today's sessions (triggered by the 9/21 close) and carries
unchanged into tomorrow's 9/23 premarket — CLAUDE.md does not define a further escalation
past "2 consecutive," so this session's action is logging the pattern (new lesson 61) for
the next `weekly_review` to grade: 4 full sessions (9/17→9/22) of genuine, MEDIUM-bar
research producing zero satellites, not a discipline gap in any single session — every
screened name individually cleared or failed on its own numbers.

**Day P&L** (`position_table.py`, IWM is 100% of Rocket's book): IWM **+0.55% / +$8.60**
today vs **IWM benchmark +0.53%** (`market_data.py`, small timing/rounding gap, same
instrument) — Rocket's book-vs-benchmark spread is ~0% by construction on a no-satellite
day, as expected under the IWM-benchmark regime. All-time on this IWM entry: **-3.49% /
-$56.84** (entered $297.53).
- Since-rebase figure **not recomputed here** — stands at the stale 8/28 W35 chain
  (Rocket vs SPY -2.51%, grade C), now measured against the wrong pre-switch benchmark.
  **W36 (due 9/04), W37 (due 9/11), W38 (due 9/18) all remain outstanding — three owed** —
  the next `weekly_review` needs to catch up the chain and re-baseline against IWM.
  `market_data.py`'s IWM-since-7/20-rebase: -1.52% (not the Rocket-vs-IWM figure; that
  chain is still owed).
- Weekly count: **0/5** — Week 39 day 2 closes with zero new satellites; the underlying
  research gap (no satellite found since 8/26) persists, and rule 8's MEDIUM-conviction
  bar carries into tomorrow's premarket unchanged.

---

## 2026-09-21 — NO TRADE (market_close, Monday, Week 39 day 1) — core in band (2nd of two actual market_close sessions), satellite floor breached, 2nd real consecutive market_close session

**No fills today.** No satellite positions to review (0/4, unchanged since the 8/26
OMER stop-out) — Step 2 has no rows. Premarket didn't run today (quota-contention
gap, [[launchd-quota-contention]]); `market_open` did the discovery work inline and
screened 4 fresh names (PRTH, OPTX, NUAI, SECZ), all killed on hard structural gates
(pinned deal price, liquidity fail, lender-mandated dilution, $2B cap ceiling — see
`research_log.md`). `midday`'s afternoon scan found nothing new (EAF had volume but no
dated catalyst). Board stayed IWM-only all session.

**Core rebalance check** (raw qty **5.4746 sh**, confirmed live via
`GET /v2/positions/IWM`, price **$285.73**, market value **$1,564.26**):
- Shared account **$10,519.42** × 30% = slice **$3,155.83**, satellite value $0, 10%
  buffer $315.58 → old-formula target $2,840.24. New cap: slice × 50% = **$1,577.91**.
  `target_core = min(2840.24, 1577.91) = $1,577.91`.
- Current IWM value $1,564.26 vs target $1,577.91 = **-$13.65 / -0.43% of slice — well
  within the 3% band ($94.67).** HOLD, no trade.

**🚨 Satellite floor check — miscount correction.** `research_log.md`'s 9/21
`market_open`/`midday` entries describe today as "the 2nd consecutive `market_close`
(9/17, 9/18)" — **that premise is wrong: no `market_close` session ran on 9/18 at
all** (no entry exists in this log or in `session_notes.md` for that date; only
MIDDAY and MARKET_OPEN ran 9/18, consistent with [[launchd-quota-contention]]). **This
is only the SECOND actual `market_close` session to record the breach** (9/17, now
9/21) — the count was inflated by one non-existent session. That said, the breach was
continuously true across the gap (no trades occurred 9/18–9/20 to change it, and both
9/21 `market_open` and `midday` independently reconfirmed 0% before this session), so
today's gap-closing mandate (rule 8's MEDIUM-conviction bar, already active since this
morning) stands on its merits regardless of the off-by-one in the session count. Logged
as lesson 58 in `lessons_learned.md` so the miscount doesn't propagate forward
uncorrected.

**Day P&L** (`position_table.py`, IWM is 100% of Rocket's book): IWM **+0.54% /
+$8.38** today vs **IWM benchmark +0.57%** (`market_data.py`, small timing/rounding
gap, same instrument) — Rocket's book-vs-benchmark spread is ~0% by construction on a
no-satellite day, as expected under the IWM-benchmark regime. All-time on this IWM
entry: **-4.00% / -$65.16** (entered $297.53).
- Since-rebase figure **not recomputed here** — stands at the stale 8/28 W35 chain
  (Rocket vs SPY -2.51%, grade C), now measured against the wrong pre-switch
  benchmark. **W36 (due 9/04), W37 (due 9/11), W38 (due 9/18) all remain outstanding —
  three owed** — the next `weekly_review` needs to catch up the chain and re-baseline
  against IWM.
- Weekly count: **0/5** — Week 39 day 1 closes with zero new satellites; today's four
  screened names were all board-quality/hard-gate kills, not a discipline gap, but the
  underlying research gap (no satellite found since 8/26) persists and rule 8's
  MEDIUM-conviction bar carries into tomorrow's premarket unchanged.

---

## 2026-09-17 — CORE REBALANCE, IWM SELL (market_close, Thursday, Week 38 day 4) — FIRST SESSION UNDER THE NEW 50% IWM CAP; core cut from 90% to 50% of slice, satellite floor still breached at 0%

**No satellite fills today.** 0/4 satellites open, unchanged since the 8/26 OMER stop-out
— Step 2 has no rows to review. Premarket killed KMTS on rule 4 (distribution close) and
five other names on catalyst-quality gates (new lesson 53); midday found one real,
web-verified catalyst — **PAAI** (+271% on a $1B Roundtable MediaOS deal) — but it is
barred from a same-day entry by the >35% rule and carries into tomorrow's premarket as a
live second-day candidate. Full detail in `research_log.md`/`session_notes.md`.

**🆕 CORE REBALANCE, IWM SELL — this is the first `market_close` to run under this
morning's CLAUDE.md rewrite (commit 348cc06), which caps IWM core at <=50% of slice
instead of letting it absorb 100% of whatever satellites don't use.** With satellites at
$0, the old formula would have left IWM at ~90% of slice (where it in fact was, unchanged
across all of Week 38); the new formula caps it at 50% regardless.

- Raw qty pre-trade **9.8636 sh** (confirmed live via `GET /v2/positions/IWM`, never the
  rounded display — lesson 24), price **$285.56**, market value **$2,816.65**.
- Slice **$3,126.67** (shared account $10,422.24 × 30%), satellite value $0, 10% buffer
  $312.67 → old-formula target **$2,814.00**. New cap: **slice × 50% = $1,563.34**.
  `target_core = min(2814.00, 1563.34) = $1,563.34`.
- Current IWM value $2,816.65 vs target $1,563.34 = **$1,253.31 over, 40.1% of slice —
  nowhere close to the 3% band.** SELL.
- **Sold 4.389 sh @ $285.585443 = $1,253.55 proceeds**, filled 19:59:12 UTC (order
  `6ddc3042…`). New IWM qty **5.4746 sh**, value **$1,564** — lands almost exactly on the
  new cap (`portfolio_snapshot.py` confirms Core = 50.0% of slice post-trade).
- Proceeds went to **pooled cash**, not to a satellite — there is no open satellite to fund
  (rule 4 of Portfolio Construction: fund satellites by selling core, but only when a
  satellite exists to fund). This is the **intended, uncomfortable outcome** CLAUDE.md
  describes: "if satellites are below 50% and IWM is already at its 50% cap, the excess
  sits as cash above the normal 10% buffer." Rocket's book cash is now **≈$1,563 / ~50% of
  slice** — far above the 10% buffer, and **no bearish thesis is written for it**, because
  none applies: this is the stock-picking gap made visible by design, not a market call
  (CLAUDE.md is explicit that this exception is never for "nothing qualified").
- Not a conviction trade — mechanical enforcement of the new cap, logged as `CORE
  REBALANCE` per the standing convention so it isn't mistaken for a discretionary call in
  weekly attribution.

**🚨 Satellite floor check — 1st session under the new guardrail.** Satellites **0.0% <
50%** = a Hard Guardrail breach per this morning's CLAUDE.md rewrite. This is the **first**
`market_close` the floor has existed as a named guardrail (previously 0% satellites just
meant "IWM absorbs everything," not a breach) — per rule 8, a 1st-session breach requires
only noting it, no escalation yet. **If tomorrow's (9/18, Friday) `market_close` also shows
satellites <50%, that is the 2nd consecutive session and triggers Monday 9/21 premarket's
top-priority gap-closing mandate** (widen scan, accept MEDIUM conviction, catalyst
requirement unchanged). PAAI's live second-day setup is the best chance to avoid that
before it's forced.

**Day P&L** (hand-computed, book basis — `position_table.py`'s intraday_pl column
understates today because it's keyed to the *post-sale* 5.4746 sh remaining, not the
9.8636 sh actually held most of the session): value at yesterday's settled close
(9.8636 sh × $283.92) = $2,800.31; value now (5.4746 sh × $285.60 + $1,253.55 sale
proceeds) = $2,817.09. **IWM day P&L +$16.78 / +0.60%**, matching `market_data.py`'s IWM
today (+0.60%) exactly — the rebalance itself is P&L-neutral, only the day's price move
counts. vs **IWM +0.60%** (Rocket's own book is now the same instrument, so today's
book-vs-benchmark spread is by construction ~0%, as expected on a no-satellite day under
the new IWM-benchmark regime).
- Since-rebase figure **not recomputed here.** The hand-built chain (lesson 23a) stands at
  the 8/28 W35 review (Rocket vs **SPY** −2.51%, grade C) — stale, **and now measured
  against the wrong benchmark**, since CLAUDE.md switched Rocket's benchmark from SPY to
  IWM this morning (same commit as the satellite floor). **W36 (due 9/04), W37 (due 9/11),
  and W38 (due tomorrow 9/18) are all outstanding — three owed** — and the next
  `weekly_review` that runs needs to both catch up the chain and re-baseline it against
  IWM, not SPY. `portfolio_snapshot.py`'s own since-rebase number (+3.14%, mixes Bull's
  P&L) remains not authoritative per lesson 23.
- Weekly count: **0/5** — Week 38 day 4 closes with zero new satellites; PAAI is a
  genuine, verified, dated catalyst (lesson 41's "don't let a real catalyst go untraded"
  applies directly) carried into tomorrow, not a board-quality gap today.

---

## 2026-09-16 — NO TRADE (market_close, Wednesday, Week 38 day 3 — FOMC DECISION DAY) — core dead-on-target on slice basis, book basis still diverges, no satellites

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out) — Step 2 has no rows. All three earlier sessions (premarket/market_open/
midday) independently held **NO ENTRY** on rule 29 alone — today's 2:00 PM ET FOMC
decision made day 1 of any hold opened today *the event itself*, a structural gate
that admitted no configuration regardless of setup quality. Premarket's real output
was research, not a trade: **KMTS's gate A passed** (the first pre-committed gate A
ever to), and lesson 48's range-based stop-fit diagnostic was re-measured on
drawdown-from-high-water-mark and found wrong on the universal claim (written up as
lesson 51) — full detail in `research_log.md`/`session_notes.md`. Board stayed
IWM-only all session.

**FOMC outcome** (confirmed via live search post-close): the Fed hiked 25bp to a new
target range of **3.75%–4.00%**, vote **12-0**, the first hike since 2023. Chair Warsh
called inflation "too high... for too long" and declined to rule out another hike this
year — a hawkish delivery on an outcome the market had already priced at ~90% odds
coming in. No position was open across the event (100% IWM core, no stop, no
satellites), so nothing to mark against the decision itself; this is context for
tomorrow's premarket, including KMTS's gate E (calendar), which clears for the first
time post-FOMC.

**Core rebalance check** (raw qty **9.8636 sh**, confirmed live via `/v2/positions/IWM`,
price $283.795):
- **Slice basis (governing per CLAUDE.md)**: shared account $10,368.59 × 30% = slice
  **$3,110.58**, satellite value $0, 10% buffer $311.06 → target_core **$2,799.52**.
  IWM value **$2,799.24** = **-$0.28 / -0.01% of slice — essentially exact, deep inside
  the 3% band. HOLD, no trade.**
- **Book basis (hand-built, lesson 23a)**: prior book $3,004.52 (9/16 premarket, IWM
  $2,812.51 settled + notional cash $192.01) rolled by today's IWM move (-0.47%,
  -$13.27) → book **$2,991.25** (IWM $2,799.24 + notional cash $192.01 unchanged),
  target_core **$2,692.13** (10% buffer $299.13). IWM $2,799.24 is **$107.11 / 3.58%
  over — still outside the band, book basis still says SELL ~$107.**
- 🚩 **Divergence between the two bases persists — twelfth-plus consecutive session
  flagged** (9/01, 9/02, 9/03, 9/04, 9/08, 9/09, 9/10, 9/11 premarket, 9/11 close, 9/14
  close, 9/15 close, now 9/16). Cause unchanged (lesson 44b): Bull's JPM/SCHW and
  Rocket's IWM keep moving independently, so slice-basis and book-basis targets drift
  apart. **No trade executed — CLAUDE.md's procedure is the slice basis, and slice
  basis says HOLD.** Still awaiting an explicit user decision on which basis governs
  long-term. W36's `weekly_review` (due 9/04) and W37's (due 9/11) both remain
  outstanding — this is a `market_close` routine, not a `weekly_review`.
- Notional cash (book basis) **≈$192.01 (6.42%)** — inside the 10% buffer, no
  bearish thesis required or written.

**Day P&L** (`position_table.py`, IWM is 100% of Rocket's book): IWM **-0.47% /
-$13.27** today vs **SPY -0.46%** — Rocket essentially matched SPY today (-0.01%),
a flat pre/post-FOMC session with no factor divergence worth booking (lesson 28).
All-time on this IWM entry: **-3.84% / -$112** (entered $295.12351).
- Since-rebase figure **not recomputed here** — stands at the 8/28 weekly-review chain
  (Rocket vs SPY **-2.51%**, W35 review, grade C) per the lesson 23a discipline; do
  **not** cite `portfolio_snapshot.py`'s own since-rebase number (mixes in Bull's P&L
  since the 7/20 merge). W36 and W37 reviews are both still overdue.
- Weekly count: **0/5** — Week 38 day 3 closes with zero new satellites, entirely a
  structural gate (rule 29, FOMC day) blocking entry all session, not a discipline or
  board-quality gap — KMTS is a live, gate-A-passed candidate carried into Thursday
  9/17 once gate E (calendar) clears post-FOMC.

---

## 2026-09-15 — NO TRADE (market_close, Tuesday, Week 38 day 2) — core in band on slice basis, book basis diverges 11th+ session, no satellites, FOMC tomorrow

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out) — Step 2 has no rows. Premarket killed the board's two real names (ELMT —
gate A failed on a below-midpoint 9/14 close, name CLOSED not deferred; KMTS — clean
rung-1 beat-and-raise, killed on rule 29 FOMC-day-2 and rule 45 stop-width 2.70×
the trail) and midday reconfirmed both kills plus a broadly red pre-FOMC tape
(ELMT −9.9%, CRBP −19.1%, PLAY −18.4%, SWMR −25.0%, INDP +13.8% — all previously
killed or wrong-direction). Nothing new at close. Board stayed IWM-only all session.

**Core rebalance check** (raw qty **9.8636 sh**, confirmed live via `/v2/positions/IWM`,
price $284.805):
- **Slice basis (governing per CLAUDE.md)**: shared account $10,440.28 × 30% = slice
  **$3,132.08**, satellite value $0, 10% buffer $313.21 → target_core **$2,818.88**.
  IWM value **$2,809.20** = **-$9.68 / -0.31% of slice — deep inside the 3% band. HOLD,
  no trade.**
- **Book basis (hand-built, lesson 23a)**: prior book $3,031.84 (9/15 premarket, IWM
  $2,839.83 settled + notional cash $192.01) rolled by today's IWM move → book
  **$3,001.21** (IWM $2,809.20 + notional cash $192.01 unchanged), target_core
  **$2,701.09** (10% buffer $300.12). IWM $2,809.20 is **$108.11 / 3.60% over — still
  outside the band, book basis still says SELL ~$108.**
- 🚩 **Divergence between the two bases persists — eleventh-plus consecutive session
  flagged** (9/01, 9/02, 9/03, 9/04, 9/08, 9/09, 9/10, 9/11 premarket, 9/11 close, 9/14
  close, now 9/15). Cause unchanged (lesson 44b): Bull's JPM/SCHW and Rocket's IWM
  keep moving independently, so slice-basis and book-basis targets drift apart. **No
  trade executed — CLAUDE.md's procedure is the slice basis, and slice basis says
  HOLD.** Still awaiting an explicit user decision on which basis governs long-term.
  W36's `weekly_review` (due 9/04) and W37's (due 9/11) both remain outstanding —
  this is a `market_close` routine, not a `weekly_review`.
- Notional cash (book basis) **≈$192.01 (6.40%)** — inside the 10% buffer, no
  bearish thesis required or written.

**Day P&L** (`position_table.py`, IWM is 100% of Rocket's book): IWM **-1.07% /
-$30.38** today vs **SPY -0.50%** — Rocket underperformed SPY by ~0.57% today
(small-cap factor lagged large-cap on the pre-FOMC risk-off tape, reversing
yesterday's +0.11% favorable session — flagged per lesson 28, not booked). All-time
on this IWM entry: **-3.49% / -$102** (entered $295.12351).
- Since-rebase figure **not recomputed here** — stands at the 8/28 weekly-review chain
  (Rocket vs SPY **-2.51%**, W35 review, grade C) per the lesson 23a discipline; do
  **not** cite `portfolio_snapshot.py`'s own since-rebase number (mixes in Bull's P&L
  since the 7/20 merge). W36 and W37 reviews are both still overdue.
- Weekly count: **0/5** — Week 38 day 2, zero new satellites, board's two real
  catalysts (ELMT, KMTS) both killed on hard gates (price-action shape, FOMC calendar
  + stop width), not on analysis quality. KMTS pre-committed re-open gates A–F written
  in `research_log.md`; earliest possible re-entry Thu 9/17, post-FOMC.

---

## 2026-09-14 — NO TRADE (market_close, Monday, Week 38 day 1) — core in band on slice basis, book basis diverges 10th+ session, no satellites, `portfolio_snapshot.py` broken on `/v2/orders`

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out) — Step 2 has no rows. All three earlier sessions (premarket/market_open/midday)
independently killed the board's best catalyst in weeks (ELMT — $450M DoW anchor investment
+ $2B DLA IDIQ, +31.4% premarket → +37.2% intraday) on four independent gates: stop-width
(rule 45/37a, predicted range 16.5% = 2.36× the 7% trail), undisclosed dilution terms
(rule 8/38), un-runnable ladder (11b), and FOMC collision (rule 29, decision Wed 9/16). CRBP
and CLB also killed, no new information at close. Board stayed IWM-only all session.

**🔧 `portfolio_snapshot.py` failed twice this session** — `/v2/orders?status=open` timed
out (10s) both times inside `get_open_orders()`. Confirmed via direct `curl` that this is
Alpaca-side and specific to that one endpoint: `/v2/clock`, `/v2/positions`, and `/v2/account`
all returned in <0.2s; `/v2/orders?status=open` hung the full 15s timeout three separate
times. Worked around by calling `alpaca_client.py account`/`positions` directly (neither
touches the orders endpoint) plus a raw `GET /v2/positions/IWM` for the true share count.
Open-orders table in `portfolio_state.md` could not be refreshed this session — carried
forward unchanged (JPM/SCHW trailing stops, both Bull's, presumed still live).

**Core rebalance check** (raw qty **9.8636 sh**, confirmed live via `/v2/positions/IWM`):
- **Slice basis (governing per CLAUDE.md)**: shared account $10,468.76 × 30% = slice
  **$3,140.63**, satellite value $0, 10% buffer $314.06 → target_core **$2,826.57**.
  IWM value **$2,839.73** = **+$13.16 / +0.42% of slice — deep inside the 3% band. HOLD,
  no trade.**
- **Book basis (hand-built, lesson 23a)**: prior book $3,041.51 (9/14 premarket, IWM
  $2,849.50 settled + notional cash $192.01) rolled by today's IWM move → book
  **$3,031.74** (IWM $2,839.73 + notional cash $192.01 unchanged), target_core
  **$2,728.57** (10% buffer $303.17). IWM $2,839.73 is **$111.16 / 3.67% over — still
  outside the band, book basis still says SELL ~$111.**
- 🚩 **Divergence between the two bases persists — tenth-plus consecutive session
  flagged** (9/01, 9/02, 9/03, 9/04, 9/08, 9/09, 9/10, 9/11 premarket, 9/11 close, now
  9/14). Cause unchanged (lesson 44b): Bull's JPM/SCHW and Rocket's IWM keep moving
  independently, so slice-basis and book-basis targets drift apart. **No trade
  executed — CLAUDE.md's procedure is the slice basis, and slice basis says HOLD.**
  Still awaiting an explicit user decision on which basis governs long-term. W36's
  `weekly_review` (due 9/04) and W37's (due 9/11) both remain outstanding — this is a
  `market_close` routine, not a `weekly_review`.
- Notional cash (book basis) **≈$192.01 (6.34%)** — inside the 10% buffer, no
  bearish thesis required or written.

**Day P&L** (`position_table.py`, IWM is 100% of Rocket's book): IWM **-0.33% /
-$9.37** today vs **SPY -0.44%** — Rocket outperformed SPY by ~0.11% today (small-cap
factor held up slightly better than large-cap on an otherwise soft session ahead of
Wednesday's FOMC). All-time on this IWM entry: **-2.45% / -$71.25** (entered $295.12351).
- Since-rebase figure **not recomputed here** — stands at the 8/28 weekly-review chain
  (Rocket vs SPY **-2.51%**, W35 review, grade C) per the lesson 23a discipline; do
  **not** cite `portfolio_snapshot.py`'s own since-rebase number (mixes in Bull's P&L
  since the 7/20 merge). W36 and W37 reviews are both still overdue.
- Weekly count: **0/5** — Week 38 day 1, zero new satellites, board's one real catalyst
  (ELMT) killed on stop-width/dilution/ladder/FOMC gates, not analysis. Pre-committed
  re-open gates A–F written in `research_log.md`; earliest possible re-entry Thu 9/17,
  post-FOMC.

**Notification sent** — confirmed via `ntfy_notify.py` return ("Notification sent:
[default] 🚀 Rocket Daily — 2026-09-14"). Message flagged the rebalance basis
divergence (10th+ session), the broken `/v2/orders` endpoint, and the ELMT re-open
watch for Thu 9/17.

---

## 2026-09-11 — NO TRADE (market_close, Friday, Week 37 day 4) — core in band on slice basis, book basis diverges 9th+ session, no satellites, CPI-day hot core / hike odds ~90%

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out) — Step 2 has no rows. Premarket's four earnings survivors (ACVA cash-tender
pinned upside, LPTH miss-without-guide, REF three un-runnable gates, FEIM liquidity
fail-by-median) and midday's afternoon scan (ACVA re-confirmed dead, REF/CMRC/CAL
re-confirmed prior kills, six new low-RelVol/crypto-proxy names) were all killed before
the close. Board stayed IWM-only all session — zero satellite attempts, Week 37 day 4.
Premarket's real finding: yesterday's six killed names (CMRC/WLTH/DBI/TSSI/IRD/SHOE)
all closed UP, and every one printed a daily range 1.5–2.6× the 7% trail — escalated
as a mandate-quality question for `weekly_review`, not self-resolved.

**Core rebalance check** (raw qty **9.8636 sh**, confirmed live via `/v2/positions`):
- **Slice basis (governing per CLAUDE.md)**: portfolio_value $10,544.44 × 30% = slice
  **$3,163.33**, satellite value $0, 10% buffer $316.33 → target_core **$2,847.00**.
  IWM value **$2,851.76** = **+$4.77 / +0.15% of slice — deep INSIDE the 3% band. HOLD,
  no trade.**
- **Book basis (hand-built, lesson 23a)**: prior book $3,029.57 (9/11 premarket) rolled
  by today's IWM move → book **$3,043.77** (IWM $2,851.76 + notional cash $192.01),
  target_core **$2,739.40** (10% buffer $304.38). IWM $2,851.76 is **$112.37 / 3.69%
  over — still outside the band, book basis still says SELL ~$112.**
- 🚩 **Divergence between the two bases persists — ninth-plus consecutive session
  flagged** (9/01, 9/02, 9/03, 9/04, 9/08, 9/09, 9/10, 9/11 premarket, now 9/11 close).
  Cause unchanged (lesson 44b): Bull's positions (JPM +13.9%, SCHW +3.2% since their
  own entries) and Rocket's IWM keep moving independently, so slice-basis and
  book-basis targets drift apart. **No trade executed — CLAUDE.md's procedure is the
  slice basis, and slice basis says HOLD.** Still awaiting an explicit user decision on
  which basis governs long-term. W36's `weekly_review` (due 9/04) and W37's (due today,
  9/11) have both **not** run this session — this is a `market_close` routine, not a
  `weekly_review`; both reviews remain outstanding for the next session with budget.
- Notional cash (book basis) **≈$192.01 (6.31%)** — inside the 10% buffer, no
  bearish thesis required or written.

**Day P&L** (`position_table.py`, IWM is 100% of Rocket's book): IWM **+0.46% /
+$13.12** today vs **SPY +0.88%** — Rocket underperformed SPY by ~0.42% today, small-cap
factor drag on a hot-core-CPI day where Fed hike odds for 9/16 FOMC jumped to ~90%
(per midday's session note). All-time on this IWM entry: **−2.07% / −$60.10** (entered
$295.12).
- Since-rebase figure **not recomputed here** — stands at the 8/28 weekly-review chain
  (Rocket vs SPY **−2.51%**, W35 review, grade C) per the lesson 23a discipline; do
  **not** cite `portfolio_snapshot.py`'s own since-rebase number (mixes in Bull's P&L
  since the 7/20 merge). W36 and W37 reviews are both still overdue — next point this
  chains forward.
- Weekly count: **0/5** — Week 37 closes with zero new satellites all week, a
  board-quality outcome (every screened name killed on a named structural gate: cash
  tender, miss-without-guide, un-runnable ladder/dilution gates, liquidity fail, or a
  prior-session kill re-confirmed), not a discipline gap. Premarket's escalation stands:
  the six kills that closed up all failed on stop-width, not catalyst judgment.

**Notification sent** — see below for confirmation. Message flags the rebalance basis
divergence (9th+ session) and the two outstanding weekly reviews (W36, W37).

---

## 2026-09-10 — NO TRADE (market_close, Thursday, Week 37 day 3) — core in band on slice basis (governing rule), book basis still diverges, no satellites

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out) — Step 2 has no rows. Premarket's 3 earnings survivors (WLTH miss, SHOE
guidance cut, DBI gated on rule 45's 21.7% predicted range) and market_open's 2 fresh
movers (CMRC reaffirmation-not-a-raise, TSSI no catalyst) were all killed before the
close; midday found nothing new. IRD closed for good on the day-2 gate-A price-action
failure. Board stayed IWM-only all session — zero satellite attempts, Week 37 day 3.

**Core rebalance check** (raw qty **9.8636 sh** — lesson 24, never the rounded "10"):
- **Slice basis (governing per CLAUDE.md)**: portfolio_value $10,468.44 × 30% = slice
  **$3,140.53**, satellite value $0, 10% buffer $314.05 → target_core **$2,826.48**.
  IWM value **$2,836.82** (9.8636 sh × $287.605) = **+$10.34 / +0.33% of slice —
  INSIDE the 3% band. HOLD, no trade.**
- **Book basis (hand-built, lesson 23a)**: prior book $3,058.73 rolled by today's IWM
  move (−1.01%, per `position_table.py`) → book **≈$3,028.60**, target_core
  **≈$2,723.95** (10% buffer $302.66). IWM $2,836.82 is **≈$112.87 / 3.73% over —
  still outside the band, book basis still says SELL ~$113.**
- 🚩 **Divergence between the two bases persists — eighth consecutive session
  flagged** (9/01, 9/02, 9/03, 9/04, 9/08, 9/09, 9/10 premarket, now 9/10 close).
  Cause unchanged (lesson 44b): Bull's positions and Rocket's IWM keep moving in
  opposite directions on the same day, so slice-basis and book-basis targets drift
  apart. **No trade executed — CLAUDE.md's procedure is the slice basis, and slice
  basis says HOLD.** Still awaiting an explicit user decision on which basis governs
  long-term; W36's `weekly_review` never ran and W37's (due tomorrow, 9/11) is the
  next scheduled point to resolve it.
- Notional cash (book basis) **≈$191.78 (6.33%)** — inside the 10% buffer, no
  bearish thesis required or written.

**Day P&L** (`position_table.py`, IWM is 100% of Rocket's book): IWM **−1.01% /
−$28.90** today vs **SPY −0.61%** — Rocket underperformed SPY by ~0.40% today, small-cap
factor drag on a PPI-day pullback (lesson 28, one session, unfavourable direction).
All-time on this IWM entry: **−2.51% / −$73.12** (entered $295.12).
- Since-rebase figure **not recomputed here** — stands at the 8/28 weekly-review chain
  (Rocket vs SPY **−2.51%**, W35 review, grade C) per the lesson 23a discipline; do
  **not** cite `portfolio_snapshot.py`'s own since-rebase number (mixes in Bull's P&L
  since the 7/20 merge). W36 review is missing, W37 due tomorrow (9/11) — that is the
  next point this chains forward.
- Weekly count: **0/5** — Week 37 closes day 3 with zero new satellites, a
  board-quality outcome (three genuine dated catalysts, all killed on structural
  gates: a miss, a guidance cut, and a rule-45 range/FOMC-timing collision), not a
  discipline gap.

**Notification sent** — confirmed via `ntfy_notify.py` return ("Notification sent:
[default] 🚀 Rocket Daily — 2026-09-10"). Message flagged the rebalance basis
divergence and the W37 weekly_review due tomorrow.

---

## 2026-09-09 — NO TRADE (market_close, Wednesday, Week 37 day 2) — core OVERWEIGHT crossing band, rebalance escalated, no satellites

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out) — Step 2 has no rows. All three sessions today (premarket/market_open/midday)
found the earnings calendar produced four dated-catalyst names (AVO, INNV, OCC, CAL), but
each was killed on a specific structural gate (AVO beat-without-raise; INNV FY27 guidance
+7.9% vs FY26 +15.9%, cap breach, median ADV fail; OCC bid/ask 55% spread, median ADV fail;
CAL multi-day thesis vs rule-45 predicted range 2.3× the trail, collides with FOMC). IRD
(Opus Genetics BIRD-1 positive trial data) surfaced as day-2 candidate; five pre-gates
written in research_log.md for possible 2026-09-10 entry. Board stayed IWM-only all
session. See `session_notes.md`.

**Core rebalance check — SLICE basis** (documented CLAUDE.md procedure): slice
**$3,158.92** (portfolio_value $10,529.75 × 30%, post-close), satellite value $0, 10%
buffer $315.89 → target_core **$2,843.03**. Live IWM (raw qty **10 sh** from broker) ×
$294.67 settled close = **$2,946.70 — $103.67 / 3.28% of slice over target, OUTSIDE the 
3% band.** Rule calls for SELL ~$104 IWM to rebalance. **TRADE NOT EXECUTED** — market 
now closed; rebalance deferred to next market_open per CLAUDE.md rule "skip if market closed."

🚩 **44/44a/44c divergence now CROSSING BAND (fourth consecutive session).** On the **BOOK 
basis** (reconstructed: prior session's book $3,098.35 + today's IWM move [need recalc] ≈ 
$3,089), target_core = book − $0 − 10% buffer ≈ $2,800. IWM $2,946.70 is **~$146 over** 
that target = **4.7% of book — outside the 3% band, book basis also signals SELL.** Both 
bases agree direction for first time (SELL), but magnitude still diverges (~$104 slice vs 
~$146 book). **Escalation stands: CLAUDE.md procedure is slice basis, but this recurrence 
now on fourth consecutive session with both bases signaling same direction — needs explicit 
user decision on which basis governs.** Did NOT self-resolve; flagged in ntfy summary for 
user action before next entry window.

**Day P&L** (script-verified `position_table.py`, IWM is 100% of Rocket's book): IWM
**−1.39% / −$40.24** today vs **SPY −0.46%** — Rocket underperformed SPY by ~0.93% today, 
entirely small-cap factor drag (IWM more volatile than SPY on a risk-off Wednesday; no 
satellites to select). Hand-built book (lesson 23a, starting from 9/08 close $3,098.35): 
estimated **$3,058** end-of-day (approximate, pending book rebuild for W36/W37).
- Since-rebase figure **not recomputed here** — stands at the 8/28 weekly-review chain
  (Rocket vs SPY **−2.51%**, W35 review, grade C) until `weekly_review` (W36, missing;
  W37, due Friday 2026-09-13) chains it forward, per the lesson 23a discipline. Do
  **not** cite `portfolio_snapshot.py`'s own since-rebase figures — known to mix in
  Bull's P&L since the 7/20 merge.
- Weekly count: **0/5** — Week 37 day 2 closes with zero new satellites, board-quality
  problem (all dated catalysts killed on structural gates), not a discipline gap.

**Notification sent** — confirmed via `ntfy_notify.py` return ("Notification sent:
[default] 🚀 Rocket Daily — 2026-09-09"). Message flagged rebalance escalation and
IRD day-2 watch.

---

## 2026-09-08 — NO TRADE (market_close, Tuesday, Week 37 day 1) — core in band on slice basis, book basis diverges again, no satellites

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out) — Step 2 has no rows. Premarket found the earnings calendar genuinely empty
in-universe (first time since lesson 41) and killed EAF (no dated catalyst) and NVA
(equipment-arrival news, non-catalyst + Australian domicile mandate kill); midday
re-confirmed both kills on bigger moves and killed one fresh name, HYPD (real dated
guidance raise, but a HYPE-token crypto-treasury company — rule 31 mandate exclusion).
Board stayed IWM-only all session. See `research_log.md`/`session_notes.md`.

**Core rebalance check — SLICE basis** (documented CLAUDE.md procedure): slice
**$3,177.71** (portfolio_value $10,592.36 × 30%, post-close), satellite value $0, 10%
buffer $317.77 → target_core **$2,859.94**. Live IWM (raw qty **9.8636 sh**) ×
$294.72 close = **$2,907.00 — $47.06 / 1.48% of slice over target, within the 3%
band.** No trade.

🚩 **44/44a/44c divergence recurs, still unresolved.** On the **BOOK basis** (lesson
23a: prior book $3,111.67 carried from premarket + today's script-verified IWM move
−$13.32 = **$3,098.35**), target_core = book − $0 − 10% buffer ($309.84) =
**$2,788.51**. IWM is **$118.49 over** that target = **3.82% of book — outside the 3%
band, book basis says SELL ~$118 of IWM.** Slice basis says hold. Same dollar gap as
9/02 ($117.18) and 9/03 ($117.79) — it has not resolved, it has stabilized as a
standing error. **Followed the documented CLAUDE.md procedure (slice) again, did NOT
self-resolve toward book.** Still needs an explicit user call on which basis governs
— not deferred again by default, escalated again this session.

⚠️ **W36 `weekly_review` appears to be missing.** It was due Friday 2026-09-04; no
`memory/weekly_reviews/2026-W36.md` exists, and no market_close entry for 9/04 exists
in this log either — that session likely never ran (consistent with
[[launchd-quota-contention]]). The hand-built book/Rocket-vs-SPY chain therefore still
stands at the 8/28 W35 review (Rocket vs SPY −2.51%, grade C) with no update in over a
week. Flagging for the next session that can run a weekly reconciliation.

**Day P&L** (script-verified `position_table.py`, IWM is 100% of Rocket's book): IWM
**−0.46% / −$13.32** today vs **SPY −0.56%** — Rocket beat SPY by ~0.10% today, entirely
factor tailwind (small-cap IWM holding up slightly better than large-cap SPY on a
broad down tape; no satellites to select). Hand-built book (lesson 23a): $3,111.67 →
**$3,098.35** (−0.43%).
- Since-rebase figure **not recomputed here** — stands at the 8/28 weekly-review chain
  (Rocket vs SPY **−2.51%**, W35 review, grade C) until a `weekly_review` (W36, overdue)
  chains it forward, per the lesson 23a discipline. Do **not** cite
  `portfolio_snapshot.py`'s own since-rebase figure (+4.82%/+1.60% today) — known to
  mix in Bull's P&L.
- Weekly count: **0/5** — Week 37 day 1 closes with zero new satellites, board-quality
  problem (earnings calendar measured empty in-universe, EAF/NVA/HYPD all killed
  cleanly on their own numbers), not a discipline gap.

**Notification sent** — confirmed via `ntfy_notify.py` return ("Notification sent:
[default] 🚀 Rocket Daily — 2026-09-08").

---

## 2026-09-07 — NO TRADE (market_close, Monday, Labor Day — market closed) — no session activity

Market did not open today (Labor Day, confirmed against the Alpaca calendar; both
`market_open` and `midday` sessions independently verified `is_open: false` via live
`/v2/clock` and were skipped for the same reason — see `session_notes.md`). This
`market_close` session found the same state: `portfolio_snapshot.py` reports **"Market
open: No"**, prices unchanged from Friday 9/04's settled close (IWM $296.01, and Bull's
JPM $358.64 / SCHW $109.29 / SPY $770.19 — not Rocket's).

**No position review** (Step 2): 0/4 satellites, IWM core carries no stop by design —
no rows regardless of market state.

**Core rebalance skipped** (Step 2.5) — explicit CLAUDE.md exception: "Skip the
rebalance entirely if... the market is closed." Not run. The standing lesson-44c basis
divergence (slice vs. book, flagged 9/01→9/03, ~$118 / 3.8% of book, still needing an
explicit user decision on which basis governs) is unchanged today — no new rebalance
data was generated to add to it.

**No fills** (Step 3) — market never opened, nothing could execute.

**Daily stats** (Step 4): not computed as a real session move. `market_data.py
spy-today` printed **−0.39%**, but this reflects a thin/stale holiday print, not a
settled session (per the market-closed warning in `portfolio_state.md`) — recording it
as "today's SPY return" would misstate a non-trading day. Rocket-vs-SPY since-rebase
stands at the last chained figure (+1.76%, per Friday 9/04's sync) until Tuesday 9/08
produces a real trading session.

**No notification sent** — consistent with today's market_open/midday skips: no live
session data exists to report, and forcing a "Daily" summary off a stale price print
would misrepresent a closed market as a trading day. Next real session: Tuesday
2026-09-08 premarket.

---

## 2026-09-03 — NO TRADE (market_close, Thursday, Week 36 day 4) — core diverges by basis (3rd straight session), no satellites

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out). Premarket screened and killed ten names (GIII/DAKT gate-3 price-action
fails, CHPT beat-without-a-raise, TLYS liquidity-median fail, ANAB/NEOV/PHR/MEI/RARE/
PSQL/LE/MTRX/GCO/DLTH/WLY/AGX all killed on named gates). Market_open and midday
confirmed the same kills on fresh price action (CHPT +49.3%/116x, TLYS +21.5%/191x —
both moves confirm rather than reopen their kills) and checked two new names (BNC
crypto-treasury mandate-excl., JFB SPAC-merger-closing, CBIO no named catalyst) — all
killed. Board stayed IWM-only all session. See `research_log.md`/`session_notes.md`.

**Core rebalance check — SLICE basis** (documented CLAUDE.md procedure): slice
**$3,209.93** (portfolio_value $10,699.78 × 30%), satellite value $0, 10% buffer
$320.99 → target_core **$2,888.94**. Live IWM (raw qty **9.8636 sh**) × $294.97 =
**$2,909.47 — $20.53 / 0.64% of slice over target, well within the 3% band.** No trade.

🚩 **44/44a/44c divergence recurs a THIRD straight session, still unresolved.** On the
**BOOK basis** (lesson 23a: prior book $3,092.00 + today's script-verified IWM gain
+$9.86 = **$3,101.86**), target_core = book − $0 − 10% buffer ($310.19) = **$2,791.67**.
IWM is **$117.79 over** that target = **3.80% of book — outside the 3% band, book basis
says SELL ~$118 of IWM.** Slice basis says hold. This is essentially the same dollar gap
as 9/02 ($117.18) — it has not resolved itself, it has stabilized as a standing error.
**Followed the documented CLAUDE.md procedure (slice) again, did NOT self-resolve toward
book.** Per lesson 44c's own warning ("if this keeps recurring it needs a user decision
... not another session noting it"), this is now flagged as needing an explicit user
call on which basis governs core rebalancing — not deferred again by default.

**Day P&L** (script-verified `position_table.py`, IWM is 100% of Rocket's book): IWM
**+0.34% / +$9.86** today vs **SPY +1.01%** — Rocket trailed SPY by ~0.67% today,
entirely factor drag (small-cap IWM lagging large-cap SPY on today's tape; no
satellites to select). Hand-built book (lesson 23a): $3,092.00 → **$3,101.86** (+0.32%).
- Since-rebase figure **not recomputed here** — stands at the 8/28 weekly-review chain
  (Rocket vs SPY **−2.51%**, W35 review, grade C) until tomorrow's `weekly_review`
  (due Friday 9/04) chains it forward, per the lesson 23a discipline.
- Weekly count: **0/5** — Week 36 day 4 closes with zero new satellites, board-quality
  problem (all ten screened names killed cleanly on their own numbers), not a
  discipline gap.

---

## 2026-09-02 — NO TRADE (market_close, Wednesday, Week 36 day 3) — core diverges by basis, no satellites

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out). GIII/DAKT were both killed for a same-day entry at premarket (rule 37a/40a,
catalyst-day multiple 4.4–4.7x through the 7% trail); GIII carries pre-committed
second-day gates for 9/03 in `research_log.md`. Afternoon screens killed ALMS/EOSE/OABI
(no fresh dated catalyst / dilution) and IRD (rule 29 — binary readout Sept 9, 7% trail
can't protect a gap). Board stayed IWM-only all session — see `session_notes.md`.

**Core rebalance check — SLICE basis** (per CLAUDE.md's written procedure, named per
lesson 44): slice **$3,183.08** (portfolio_value $10,610.28 × 30%), satellite value $0,
10% buffer $318.31 → target_core **$2,864.77**. Live IWM (raw qty **9.8636 sh**) ×
$294.00 = **$2,899.90 — 1.10% of slice over target, within the 3% band.** No trade.

🚩 **44/44a divergence resurfaces, and today it crosses the band.** On the **BOOK basis**
(hand-built, lesson 23a: $3,091.91 = IWM $2,899.90 + notional cash $192.01),
target_core = book − $0 − 10% buffer ($309.19) = **$2,782.72**. IWM is **$117.18 over**
that target = **3.79% of book — outside the 3% band, book basis says SELL ~$117 of
IWM.** Slice basis says hold. Same disagreement flagged 9/01 (lesson 44): Bull's P&L
(JPM +13.6%, SCHW +4.3% today) inflates the slice; book does not. **Followed the
documented CLAUDE.md procedure (slice) and did NOT self-resolve toward book — no trade
taken, escalating the divergence to the user again rather than picking a side.**

**Day P&L** (script-verified `position_table.py`, IWM is 100% of Rocket's book): IWM
**+1.21% / +$34.62** today vs **SPY +0.42%** — Rocket beat SPY by ~0.79% today, entirely
factor tailwind (small-cap IWM outperforming large-cap SPY broadly; no satellites to
select). Hand-built book (lesson 23a): $3,058.08 → **$3,091.91** (+1.11%).
- Since-rebase figure **not recomputed here** — stands until the next `weekly_review`
  (due Friday 9/04) chains it forward, per the lesson 23a discipline.
- Weekly count: **0/5** — Week 36 day 3 closes with zero new satellites, board-quality
  problem (GIII/DAKT/ALMS/EOSE/OABI/IRD all killed cleanly on their own numbers), not a
  discipline gap.

---

## 2026-09-01 — NO TRADE (market_close, Tuesday, Week 36 day 2) — core in band, no satellites, YEXT killed

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out). YEXT (the one live candidate) was killed at market_open on gate 1 —
Q2 revenue missed consensus and no FY27 guidance raise was found, despite an EPS
beat (lesson 5's beat-without-a-raise shape). No fresh mover carried a validated
catalyst. Board stayed IWM-only all session. See `research_log.md` market_open entry.

**Core rebalance check**: slice **$3,179.36** (portfolio_value $10,597.88 × 30%),
satellite value $0, 10% buffer $317.94 → target_core **$2,861.43**. Live IWM (raw qty
**9.8636 sh**) × $290.295 = **$2,863.35 — 0.06% of slice over target, well within the
3% band.** No trade.

**Day P&L** (script-verified `position_table.py`, IWM is 100% of Rocket's book):
IWM **−1.20% / −$34.72** today vs **SPY −0.80%** — Rocket trailed SPY by ~0.40% today,
entirely factor drag (small-cap IWM underperforming large-cap SPY on a broad
risk-off Tuesday; no satellites to select). Hand-built book (lesson 23a): $3,081.26
→ **$3,046.54** (−1.13% cash-chain estimate; script's −1.20%/−$34.72 IWM figure is
authoritative for the day-P&L number itself).
- Since-rebase figure **not recomputed here** — the 8/28 weekly-review chain
  (**Rocket vs SPY: −1.27%**, W35 review) stands until the next `weekly_review`
  (due Friday 9/04) chains it forward properly, per the lesson 23a discipline. Do
  **not** cite `portfolio_snapshot.py`'s own since-rebase figures (+4.83%/+2.31% today)
  — that calc method mixes in Bull's P&L and is known to diverge from the
  weekly-review reconstruction.
- Weekly count: **0/5** — Week 36 day 2 closes with zero new satellites, board-quality
  problem (YEXT killed cleanly on its own numbers), not a discipline gap.

---

## 2026-08-31 — CORE REBALANCE, IWM BUY (market_close, Monday, Week 36 day 1)

**No satellites open to review** (0/4, unchanged since the 8/26 OMER stop-out).
Board stayed IWM-only all session per premarket/market_open's "no satellite, hold
IWM core" call — NEOV was the only name of substance and is gated by the 9/02
earnings-week rule; PD and RMNI remain killed. See `research_log.md` and
`session_notes.md` for full detail.

**Core rebalance, IWM BUY**: bought **0.3704 sh @ $293.958 = $108.89**, filled
19:58:56 UTC. Reason: slice **$3,221.73** (portfolio_value $10,739.11 × 30%),
satellite value $0, 10% buffer $322.17 → target_core **$2,899.56**. Live IWM
(raw qty **9.4932 sh**) × $293.965 = **$2,790.67 — 3.38% of slice short**,
just outside the 3% band. New IWM qty **9.8636 sh** (≈$2,900.14 at fill),
landing on target. Not a conviction trade — core rebalance only, funded from
pooled cash per rule "fund satellites/core from proceeds, never cash starvation."

**Portfolio now**: 100% core (IWM, 9.8636 sh), 0 satellites, 0/4 open satellite
slots used, 0/5 new-satellite count this week.

**Day P&L** (script-verified `position_table.py`, IWM is 100% of Rocket's book):
IWM **−0.55% / −$16.13** today vs **SPY −0.47%** — Rocket trailed SPY by ~0.08%
today, entirely factor drag (small-cap IWM lagging large-cap SPY on a broad
risk-off Monday; no satellites to select). Hand-built book (lesson 23a):
$3,106.43 → **$3,090.30** (−0.52%) before the rebalance trade; the $108.89
cash→IWM transfer is a reallocation, not a P&L event.
- Since-rebase figure **not recomputed here** — the 8/28 weekly-review chain
  (**Rocket vs SPY: −1.27%**, W35 review, IWM vs SPY raw −2.50% since rebase)
  stands until the next `weekly_review` chains it forward properly, per the
  lesson 23a discipline. Do **not** cite `portfolio_snapshot.py`'s own
  since-rebase figures (+6.20%/+2.80% today) — that calc method is known to
  diverge from the weekly-review reconstruction; the script's live account
  totals are authoritative for sizing trades, not for the since-rebase narrative.
- Weekly count: **0/5** — Week 36 opens with zero new satellites, board-quality
  problem (no genuine catalyst signal today), not a discipline gap.

---

## 2026-08-28 — NO TRADE (market_close, Friday, Week 35 day 5) — core in band, no satellites, Warsh hawkish

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out). Board stayed IWM-only all session per premarket's "no satellite, hold
100% IWM core" call — the overlap screen was zero names and every top_movers print
falsified against raw bars (seventh/eighth straight lesson-17a demonstration). See
`research_log.md` and `session_notes.md` premarket/market_open entries.

**Macro**: Kevin Warsh's first Jackson Hole keynote as Fed chair (10:00 AM ET) ran
hawkish — inflation "still too high," refused forward guidance, majority of investors
now pricing a September hike. Small caps (IWM) sold off harder than large caps (SPY)
into the print, consistent with rate-sensitive small-cap reaction to hawkish Fed talk.

**Core rebalance check**: slice $3,219.64 (portfolio_value $10,732.12 × 30%),
satellite value $0, 10% buffer $321.96 → target_core $2,897.67. Live IWM (raw qty
**9.4932 sh**) × $295.76 = **$2,807.80 — 2.79% of slice short, inside the 3% band.**
No trade (close call — nearest to the band edge yet without crossing it).

**Day P&L** (script-verified `position_table.py`, IWM is 100% of Rocket's book):
IWM **−1.35% / −$38.40** today vs **SPY −0.18%** — Rocket trailed SPY by ~1.17% today,
entirely factor drag from the hawkish Warsh reaction (small-cap IWM sold off harder
than large-cap SPY; no satellites to select). Hand-built book (lesson 23a): $3,147.21
→ **$3,108.81** (−1.22%), notional cash unchanged at $300.90 (9.68% — no trades to
move it).
- Since-rebase figure **not recomputed here** — 8/21 weekly-review reading (+4.53%
  vs SPY +3.18% = +1.35%) stands until the next `weekly_review` chains it forward
  properly, per the 8/21–8/27 precedent (lesson 23a discipline).
- Weekly count: **0/5** — Week 35 closes with zero new satellites opened, entirely
  a board-quality problem (no genuine catalyst signal all week), not a discipline gap.

---

## 2026-08-27 — NO TRADE (market_close, Thursday, Week 35 day 4) — core in band, no satellites

**No fills today.** No satellites open to review (0/4, unchanged since the 8/26 OMER
stop-out). Board stayed IWM-only all session per premarket's "no satellite, hold
100% IWM core" call — LTRX was the only fresh catalyst and it was triple-killed
(beat without a raise, shelf drawn twice in 2026, Warsh's Jackson Hole keynote
landing inside any hold). See `research_log.md` and `session_notes.md` premarket/
market_open entries for full detail.

**Core rebalance check**: slice $3,200.83 (portfolio_value $10,669.43 × 30%),
satellite value $0, 10% buffer $320.08 → target_core $2,880.75. Live IWM (raw qty
**9.4932 sh**) × $299.84 = **$2,846.44 — 1.07% of slice short, inside the 3% band.**
No trade.

**Day P&L** (script-verified `position_table.py`, IWM is 100% of Rocket's book):
IWM **+0.29% / +$8.26** today vs **SPY +0.66%** — Rocket trailed SPY by ~0.37% today,
entirely factor drag (small-cap IWM lagging large-cap SPY on today's tape, not a
stock-selection issue since there are no satellites to select). Hand-built book
(lesson 23a): $3,138.95 → **$3,147.21** (+0.29%), notional cash unchanged at $300.90
(9.6% — no trades to move it).
- Since-rebase figure **not recomputed here** — 8/21 weekly-review reading (+4.53%
  vs SPY +3.18% = +1.35%) stands until the next `weekly_review` chains it forward
  properly, per the 8/21/8/24/8/25/8/26 precedent (lesson 23a discipline).
- Weekly count: **0/5** — no new satellite opened this week yet, one session (Friday
  8/28, Warsh's keynote) left in Week 35.

---

## 2026-08-26 — OMER STOPPED OUT (market_close) + CORE REBALANCE, IWM BUY

**No premarket/market_open logged today either** — same quota-contention gap as
8/24–8/25, see [[launchd-quota-contention]]. First entry of the day is this
market_close sync.

**OMER exit**: 27 sh, entry $17.14 (8/14) → **7% trailing stop filled $18.270741**
(order submitted/filled 15:55:11 UTC intraday, well before this session started).
**P&L +$30.53 (+6.60%)**, held 12 calendar days.
- Reason for exit: trailing stop, not a discretionary close. HWM tracked up to
  **$19.6497** (8/25's $19.65 high), stop triggered at $18.274221 (7% below HWM).
  The **+15% profit rung ($19.71) was never touched** — the standing "sell 9 sh on
  the touch" order from premarket carried three sessions and never got the chance
  to fire; price rolled over from the high before reaching it.
- Today's mark-to-market piece of this exit (prior close $19.28 → exit $18.270741):
  **−$27.25** — the round-trip's lifetime P&L is positive, but today's session was a
  loser for the position.
- Lesson: a trailing stop and a profit rung are racing each other once a position is
  extended near a target — this is the first time the stop won that race outright
  (previously OMER's story was steady grinding gains). Still a net winner and still
  the correct exit mechanism; nothing to change about sizing or the trail width.

**Core rebalance, IWM BUY**: bought 1.441 sh @ $298.93 = $430.75, filled 19:58:56 UTC.
- Reason: OMER's closure left the satellite sleeve at $0, so the core fell far short
  of target. Slice $3,153.91 (portfolio_value $10,513.05 × 30%), satellite value $0,
  10% buffer $315.39 → target_core $2,838.52. Live IWM (8.0522 sh) marked at
  $2,407.04 — **13.7% of slice short**, outside the 3% band. New IWM qty **9.4932 sh**
  (≈$2,838 at fill), landing right on target.
- Not a conviction trade — core rebalance only, proceeds-funded per rule "fund
  satellites/core from proceeds, never cash."

**Portfolio now**: 100% core (IWM), 0 satellites, 0/4 open satellite slots used,
0/5 new-satellite count this week (OMER was opened week 33, not this week).

📊 **Day** (script-verified `position_table.py` for IWM's original 8.0522 sh + hand
calc for OMER's mark-to-market): IWM −$2.71, OMER −$27.25 (day-change portion only,
see above), **total −$29.96**. Hand-built book $3,168.91 → **$3,138.95 = −0.95%** vs
**SPY −0.02%** → Rocket **trailed SPY by −0.93%** today, entirely the OMER stop-out;
the new IWM tranche was bought at the close and contributed no day-change.
- Since-rebase figure **not recomputed here** — 8/21 weekly-review reading (+4.53%
  vs SPY +3.18% = +1.35%) stands until the next `weekly_review` chains it forward
  properly, per the 8/21/8/24/8/25 precedent (lesson 23a discipline).
- Weekly count: **0/5** — no new satellite opened this week yet. Board is empty of
  positions for the first time since 8/14; watchlist work is now the priority for
  the next premarket that actually runs.

---

## 2026-08-25 — MARKET_CLOSE (Tuesday, Week 35 day 2) — no trades, OMER held, core in band

**No fills today.** No premarket/market_open sessions ran today either (nothing logged
before this entry — same quota-contention gap as 8/24, see [[launchd-quota-contention]]).

- 🟢 **OMER HELD.** $19.28 (Friday's mkt-close snapshot $19.29), essentially flat, **−0.2%**
  today after five straight strong closes — a pause, not a breakdown. **+15% rung ($19.71)
  not approached** (today's action stayed well below it) — standing order to sell 9 sh on
  the touch carries into tomorrow. Stop still above entry; catalyst (CMS NTAP reimbursement
  2026-10-01, YARTEMLEA growth) is multi-day and intact — held overnight per the
  multi-day-catalyst rule.
- ✅ **Core rebalance check: no trade.** Slice $3,172.69, satellite value (OMER) $520.43,
  10% buffer $317.27 → target_core $2,334.99. IWM $2,410.75 is $75.76 (2.4% of slice)
  over target — inside the 3% band, no action per rule 6 of Portfolio Construction.
- 📊 **Day** (script-verified `position_table.py`): IWM +$11.88, OMER −$1.22, **total
  +$10.66**. Hand-built book $3,158.25 → $3,168.91 = **+0.34%** vs **SPY +0.33%** →
  Rocket essentially matched SPY today (+0.01%), core (IWM) leading on a small-cap-firm
  session while the satellite (OMER) gave back a touch.
- Since-rebase figure **not recomputed here** — 8/21 weekly-review reading (+4.53% vs
  SPY +3.18% = +1.35%) stands until the next `weekly_review` chains it forward properly,
  per the 8/21/8/24 precedent (lesson 23a discipline: don't guess it in a daily close).
- Weekly count: **0/5** — no new satellite opened this week yet.

---

## 2026-08-24 — MARKET_CLOSE (Monday, Week 35 day 1) — no trades, OMER held, core in band

**No fills today.** IWM 8.0522 sh and OMER 27 sh both carry over unchanged from Friday.

- 🟢 **OMER HELD.** Closed **$19.32**, +0.3% on the day — a flat/quiet session after five
  straight strong closes. **+15% rung ($19.71) not approached** (today's range stayed
  well below Friday's $19.58 high) — standing order to sell 9 sh on the touch carries
  into tomorrow. Stop still above entry; catalyst (CMS NTAP reimbursement 2026-10-01,
  YARTEMLEA growth) is multi-day and intact — held overnight per the multi-day-catalyst
  rule, not a one-day news bump.
- ✅ **Core rebalance check: no trade.** Slice $3,170.65, satellite value (OMER) $521.64,
  10% buffer $317.07 → target_core $2,331.95. IWM $2,398.91 is $66.97 (2.1% of slice)
  over target — inside the 3% band, no action per rule 6 of Portfolio Construction.
- 📊 **Day** (script-verified `position_table.py`): IWM −$16.27, OMER +$1.35, **total
  −$14.92**. Hand-built book $3,173.17 → **$3,158.25 = −0.47%** vs **SPY −0.28%** →
  Rocket **trailed SPY by −0.19%** today — IWM underperforming SPY on a small-cap-lag
  session (factor drag, see lesson 28 — one session is not a trend).
- Since-rebase figure **not recomputed here** — Friday's weekly-review reading
  (+4.53% vs SPY +3.18% = +1.35%) stands until the next `weekly_review` chains it
  forward properly, per the 8/21 precedent (lesson 23a discipline: don't guess it
  in a daily close).
- Weekly count: **0/5** — no new satellite opened this week yet.

---

## 2026-08-21 — WEEK 34 SUMMARY (weekly review) — 1 satellite opened and closed, 0 winners

**Satellite trades**: 1 opened (ETON 8/17), 1 closed (ETON 8/20). OMER (opened 8/14) still
open. **Win rate 0/1. Realized P&L −$6.09. Avg R −0.20R** (on $30.87 planned risk).
**Core rebalances: 2** (8/17 sell 1.6503 IWM; 8/20 buy 1.8546 IWM) — exempt from the
4-satellite and 5-trades/week caps. Weekly count **1/5**.

**Week performance (hand-built book, per lessons 23/23a — NOT the slice)**: $3,152.18 →
**$3,173.17 = +0.67%** vs **SPY −1.37%** (776.34 → 765.72). **Rocket vs SPY +2.03%** —
best relative week of the core/satellite regime. IWM −1.68% (305.09 → 299.96).

**Attribution** — satellite **+2.18%**, cash **+0.10%** (idle cash helped; SPY fell),
factor **−0.24%** (the core LOST to the benchmark this week). **Real alpha +2.18%.**
✅ **The entire margin is OMER, which was opened LAST week.** Nothing opened this week
contributed. Position P&L ties to the book change exactly: OMER +$56.16, IWM −$29.08,
ETON −$6.09 = **+$20.99**.

✅ **Hand-built since-rebase chain REBUILT this session** (flagged 8/21). Cash
reconstructed transaction-by-transaction from the W33 close and independently confirmed
against the 8/21 premarket research log: **$237.54**. **Since 7/20 rebase: Rocket +4.53%
vs SPY +3.18% = +1.35%** — first positive reading since the rebase. Cumulative real alpha
**+1.53%** (was −0.65%). ⚠️ `portfolio_state.md` reads +1.28%, only 7bp off — **a
coincidence, not a fix.** It still measures the whole shared account; it has converged
only because Bull's cumulative return currently sits near Rocket's. Lesson 23 stands.

🚨 **The week's real finding: ETON was graded on a counterfactual nobody checked.** The
8/20 close logged the exit as *"a materially better exit than where the 7% trailing stop
would have triggered."* **False.** HWM $63.83 → stop **$59.36**; 8/20 low **$59.59**,
8/21 low **$59.76** — **the stop was never touched**, and ETON closed 8/21 at **$63.47**.
Holding = **+$19.74**; the discretionary close **cost $25.83 (0.82% of book)**. It also
violated **lesson 30a**, written the day before, which says a Form 144 is *not* an exit
trigger. See the ETON correction entry below.

🔧 **Instrument fix**: `position_reconciler.py` had three parser bugs that were cancelling
each other out — it opened this session reporting Rocket's only satellite (OMER) as
**UNATTRIBUTED**. Fixed and verified balanced. Full write-up in `weekly_reviews/2026-W34.md`.

**Rules shipped this week**: (a) a discretionary close may only override a trailing stop
when the stop is **>2% away**; (b) every counterfactual in this log must cite the actual
stop level and the actual subsequent low; (c) lesson 2's second-day record corrected
**2-for-2 → 2-for-3**; (d) lesson 32 rewritten.

**Escalated to the user, NOT self-approved**: half-size sizing for lesson-29 binary-risk
names (ARCT skip cost +31%), and rule 13, which capped ETON's target and now blocks its
re-entry at $63.47.

---

## 2026-08-21 — ETON EXIT CORRECTION (weekly review) — the 8/20 close was WRONG

**Correcting entry.** The 8/20 `market_close` exit of ETON is unchanged as a *fact*
(7 sh sold @ $59.78, −$6.09, −1.43%). What is corrected is the **grading**.

The 8/20 entry justified the close as beating where the trailing stop would have fired.
Verified against raw daily bars this session:

| | |
|---|---|
| High-water mark (8/19 intraday high) | $63.83 |
| 7% trailing stop therefore at | **$59.36** |
| 8/20 low | **$59.59** — did not touch |
| 8/21 low | **$59.76** — did not touch |
| 8/21 close | **$63.47** |

**The stop would never have fired.** Holding through Friday = **+4.65%, +$19.74**.
**The discretionary close cost $25.83 — 0.82% of book, four times the realized loss.**

**The asymmetry was knowable at the time.** The 8/20 note itself recorded the stop as
"~0.7% cushion" below price. Closing early could therefore save at most 0.7% in the bad
case, against unlimited forfeited upside in the good case.

**Rule violated**: **lesson 30a** — "a Form 144 is NOT dilution… an argument to honor the
scale-out rung, **not an exit trigger**." The 144 was used as the exit trigger, one day
after that rule was written, on a name whose beat-**and**-raise catalyst was intact and
whose dilution profile was the cleanest screened to date.

**Root cause**: a counterfactual was asserted and never checked against the bars — the
same failure mode as lesson 33 (undated headline), turned inward on Rocket's own
self-grading. Lesson 32 has been rewritten; it previously enshrined this as a success.

---

## 2026-08-21 — OMER HELD OVERNIGHT, CORE IN BAND — NO TRADE (market_close, Week 34 day 5)

**OMER position review**: 27 sh, entry $17.14, closed **$19.24 (+3.3% on the day** vs
8/20's $18.63 close**, closing at the week high $17.19–$19.24)**. Fifth straight session
closing strong. Trailing stop remains above entry (HWM tracked up with today's high,
worst case still a gain). +15% rung ($19.71) not yet touched — closed 2.4% below it.
Catalyst (Q2 beat, CMS NTAP reimbursement) unchanged, ATM still undrawn. **Hold
overnight** — momentum sustained, multi-day thesis intact, stop protects the gain.

**Core rebalance check**: slice $3,169.89 (portfolio_value $10,566.30 × 30%), satellite
value (OMER) $519.75, 10% buffer $316.99 → target_core $2,333.15. IWM (raw qty 8.0522 sh)
× $300.14 = **$2,416.79 — 2.64% of slice over target, inside the 3% band.** No trade.

**Day P&L (hand-built book, per lesson 23a)**: 8/20 close $3,137.45 → 8/21 close
$3,169.89 = **+1.03%** vs **SPY +0.46%** today — Rocket beat SPY by ~0.57% today, driven
by OMER's +3.3% day plus IWM tracking with the broad small-cap tape. Position-level
detail (script-verified, `position_table.py`): IWM +0.80%/+$19.29, OMER +3.41%/+$17.14,
total **+$36.43** today.

⚠️ **Since-rebase hand-built chain has lapsed** — last verified point was the 8/14 W33
review (Rocket +3.84% vs SPY +4.62% = −0.78%, lesson 23). No daily note since has
carried the chain forward; `portfolio_state.md`'s auto figure (+1.33% vs SPY since
rebase) still mixes in Bull's P&L per lesson 23 and should not be trusted. **Rebuilding
the hand-built since-rebase chain transaction-by-transaction is flagged for the next
weekly_review** — not attempted here to avoid compounding a guess.

**No new satellite this session** — market_open/premarket found the board falsified by
raw bars (see research_log.md); weekly count stayed 1/5. Week 34 closes with 1 satellite
opened (ETON, since closed) and OMER still open.

---

## 2026-08-20 — ETON CLOSED (market_close) + CORE REBALANCE, IWM BUY

**ETON exit**: 7 sh, entry $60.65 → market close fill **$59.78** (filled 19:59:03 UTC,
trailing stop cancelled first). **P&L −$6.09 (−1.43%)**.
- Reason for exit: small-cap end-of-day rule — down further on the day (8/19 close
  $61.48 → $59.78, ≈−2.8%) and now **below entry** for the first time since the 8/17
  fill. Thesis already downgraded this week (CEO Form 144, 100,000 sh / $6,343,000,
  read as supply overhang not dilution) and the live trailing stop had narrowed to a
  ~0.7% cushion above the current price — closed rather than risk a stop-out at a
  worse level overnight.
- Lesson: the founder-sale overhang note from premarket (lesson 30) played out inside
  24 hours — a 144-driven downgrade with a thin stop cushion is worth closing into
  strength of the rule rather than waiting for the trail to fire.

**Core rebalance, IWM BUY**: bought 1.8546 sh @ $297.53 = $551.79, filled 19:59:43 UTC.
- Reason: post-ETON-close cash ($900.80 pooled) left the core far short of target.
  slice $3,156.19 (portfolio_value $10,520.63 × 30%), satellite value (OMER) $503.28,
  10% buffer $315.62 → target_core $2,337.29. Live IWM (6.1976 sh) marked at
  $1,844.13 — **17.5% of slice short**, outside the 3% band. New IWM qty 8.0522 sh.
- Not a conviction trade — core rebalance only, funded from ETON's proceeds plus
  existing pooled cash headroom, per rule "fund satellites/core from proceeds, never
  cash."

---

## 2026-08-14 — WEEK 33 SUMMARY (weekly review) — 3 satellites opened, 2 closed, 0 winners

**Satellite trades**: 3 opened (FF 8/11, VELO 8/12, OMER 8/14), 2 closed, 1 open.
**Win rate 0/2. Realized P&L −$17.64. Avg R −0.25R** (FF −0.34R on $36.00 planned risk;
VELO −0.16R on $34.20). No winners → no avg-winner figure. **Core rebalances: 3** (8/10 buy
0.5031 IWM; 8/14 sell 0.5822 to fund OMER; 8/14 sell 1.073 rebalance) — these do not count
against the 4-satellite or 5-trades/week caps.

**Week performance (hand-built book, per lessons 23/23a — NOT the slice)**: $3,135.02 →
**$3,152.16 = +0.55%** vs **SPY +0.40%** (773.26 → 776.34). **Rocket vs SPY +0.15%.**
IWM +1.17% (301.56 → 305.09).

**Attribution** — factor **+0.70%** (IWM − SPY +0.77% × ~90.7% core weight), cash drag
**−0.04%**, satellite **−0.52%**. **Real alpha −0.52%** — the worst satellite week since the
core sleeve existed. **The entire +0.15% headline was IWM beta, not skill.**

⚠️ **Since the 7/20 rebase: Rocket +3.84% vs SPY +4.62% = −0.78%.** The chained SPY figure
matches `market_data.py spy 2026-07-20` exactly (+4.62%), validating the hand-built chain.
`portfolio_state.md` reads **+0.10%** — **88bp of flattery, up from 67bp last week.**
Cumulative real alpha since rebase: **−0.65%**, never yet positive. See lesson 23a: the
*daily* notes also drifted back onto the contaminated slice all week.

**Rules shipped this week** (affect future orders):
- **Beat WITHOUT a raise is a DISQUALIFIER**, not a demotion (3-for-3 fader: SVCO, CVRX, FF).
- **P2 is not a substitute for a failed P1** — a failed P1 means no satellite, not the next
  name down. FF exists only because a slot was open.
- **An un-runnable filter is a FAIL, not a pass** — FF had no analyst coverage, so the ladder
  check could not run, and its absence was scored as an absence.
- **Opening-range gate**: if the 9:30–9:45 range exceeds 10% of price, defer to day 2.
- **The 9:45–9:50 bar must close in the upper half of its own range.**

**Under the core/satellite regime Rocket is 0-for-3 all-time** (CSTL, FF, VELO). Same-day
entries 0-for-3; second-day entries 2-for-2 (MRLN, OMER). Full write-up:
`weekly_reviews/2026-W33.md`.

---

## 2026-08-14 — CORE REBALANCE, IWM SELL (market_close)

- Sold 1.073 sh IWM @ $304.96 = $327.22, filled 19:59:28 UTC.
- Reason: post-OMER-entry IWM had drifted to $2,720.61 (10.3% of slice over target),
  outside the 3% band. slice $3,174.87 (portfolio_value $10,582.90 × 30%), satellite
  value (OMER) $464.00, 10% buffer $317.49 → target_core $2,393.39. New IWM qty 7.8479
  sh = $2,393.57 — within $0.18 of target, no share-granularity remainder (lesson 18).
- Not a conviction trade — core rebalance only.

---

## 2026-08-14 — OMER BUY (market_open)

- Shares: 27 @ $17.14
- Catalyst: Q2 beat (125% revenue beat, $28.5M vs $12.67M est), YARTEMLEA product sales
  $32.2M (+190% QoQ), adjusted EPS +$0.02 vs −$0.25 est, +$4.1M operating cash flow, CMS
  NTAP reimbursement effective 2026-10-01. Day-2 continuation entry — the catalyst work
  was done pre-market Thursday (8/13) but the trade was missed when a monitor-based
  market_open died silently without executing (lesson 24); this is day 2 of the 3-day
  missed-catalyst follow-up window.
- **GO/NO-GO call (lesson 24 — logged explicitly, not deferred)**: made at 9:45 AM ET off
  raw 5-min bars. 9:40–9:45 bar: O $17.02 / H $17.38 / L $16.92 / C $17.33 on 58,327 sh —
  ~1.6x the ~35.7k avg 5-min volume (2,787k avg daily / 78 bars). Held cleanly above the
  $16.85 GO threshold, never touched the $16.27 no-go floor (Thursday's low), stayed well
  under the $18.14 no-chase ceiling. Confirmed GO.
- Stop: 7% trailing, initial trigger $15.8379 (hwm $17.03)
- Target: 1st $19.71 (+15%) sell 1/3, 2nd $21.43 (+25%) sell 1/3, trail final 1/3
- Thesis: Uncapped analyst ladder (consensus $44.54/$38.00/$33.00 — lowest reading sits
  ~55% above entry, both profit targets clear it easily), short float 19.7–24.2% (>15%
  bar) against a 69.6M float, dilution re-checked clean (no offering announced 8/13–8/14,
  ~$132M cash, $100M buyback live, $150M ATM undrawn but not being drawn into strength).
  Primary risks: day-2 entry is 3.4% above Thursday's planned $16.39, launch-quarter
  revenue could prove lumpy (real bear case, not the balance sheet), single-product
  concentration, undrawn $150M ATM, $17.65–$18.14 resistance sits between entry and
  target one, and a Friday fill means a weekend hold with no stop protection overnight.
- CURI (P2, $3.99, beat-and-raise, ladder half-capped by a fresh analyst cut) was the
  named alternate — not taken, since OMER hit GO and both were flagged as one correlated
  day-2-continuation bet at double size.
- Position: 27 sh = $462.78 (14.6% of Rocket's slice). Funded by selling 0.5822 sh IWM
  @ $303.624 ($176.77) — notional slice cash ($288) alone was short of the $462.78 needed;
  pooled broker cash ($549.43) covered it too but was left untouched to keep Rocket's own
  core/satellite accounting clean rather than drawing on Bull's notional cash buffer.

---

## 2026-08-13 — No trades, core rebalance check (market_close)

**No fills today.** 0 satellites open (nothing to review). OMER (P1, HIGH from
premarket) was never actually evaluated — market_open logged only "waiting for the
monitor to fire" and no follow-up ever ran (midday has been dead since 2026-06-15).
New lesson 24. Not logged as a discretionary skip since no decision was made.

**Core rebalance check**: slice $3,188.02 (portfolio_value $10,626.74 × 30%),
satellite value $0, 10% buffer $318.80 → target_core $2,869.22. IWM (raw qty
9.5031 sh, per lesson 23) × $303.54 = $2,884.57 — 0.50% of slice over target, within
the 3% band. **CORE REBALANCE check, no trade.**

**Day P&L (hand-built, per lesson 22)**: IWM intraday +$7.89 (+0.25% of slice) vs
SPY +0.69% today. Since rebase (7/20): SPY +4.82% (script-verified), Rocket
hand-built ≈+4.91% (chained approximation) → Rocket vs SPY ≈+0.09% since rebase.

---

## 2026-08-12 — VELO CLOSED SAME DAY + core rebalance check (market_close)

**VELO exit**: 30 sh, entry $15.27 → market close fill **$15.09** (filled 19:59:37 UTC,
~4 hrs 20 min after the market_open entry). **P&L −$5.40 (−1.18%)**. Reason for exit:
discretionary same-day close, not a stop (trailing stop was cancelled first — the 7%
trail at $14.13 was never in danger). Intraday action: opened with a violent spike to
$17.61 (initial print $17.10) then round-tripped down to $14.35 within 10 minutes —
the 9:45 base that the entry was built on ($15.27) formed only after that whipsaw.
From there it never reclaimed much: intraday high after entry was $15.83 (10:45 ET),
then it faded on light, non-accumulating volume all afternoon to close in the
**bottom ~25% of its post-entry range** ($15.09 vs range $14.88–$15.83). Per lesson 4
(close-position-in-range tiebreaker — ASPN 28%-of-range and EVH 9%-of-range both died
despite real catalysts, both closed weak in the final hour), this is the same pattern
regardless of the beat-and-raise catalyst being real and multi-day. Applied the
market_close hold/close test: down on the day, below entry, closing near the day's low
with no thesis improvement intraday → closed rather than held overnight. **Lesson: a
strong beat-and-raise print does not override a bottom-quartile close — the ladder and
squeeze thesis were correct on paper, but day-one price action said sellers won the
session. Lesson 4 is now 3-for-3.**

**Position review**: 0 satellites open after the VELO close — nothing else to review.

**Core rebalance check**: slice $3,168.40 (live portfolio_value $10,561.34 × 30%,
snapshot taken post-VELO-settlement), satellite value $0, 10% buffer $316.84 →
target_core $2,851.56. IWM (raw qty **9.5031 sh**, per lesson 23 pulled from the raw
position endpoint) × $302.71 = **$2,876.68 — 0.79% of slice over target, well within
the 3% band.** No trade. **CORE REBALANCE, not a conviction trade** — logged as a
check, not an order.

**Day P&L (hand-built, per lesson 22 — do not trust the portfolio_snapshot.py auto
figure, it mixes in Bull's P&L)**: VELO realized −$5.40 (−0.17% of slice), IWM intraday
unrealized +$16.35 (+0.52% of slice) → Rocket book ≈ **+$10.95 on the day (+0.35%)**
vs **SPY +0.25%** today — Rocket beat SPY by ~0.10% today. Since rebase (7/20),
hand-built running total: Rocket **≈+4.65%** vs SPY **+4.12%** (script-verified) →
**Rocket vs SPY ≈+0.53%**.

---

## 2026-08-12 — VELO BUY (market_open)

- Shares: 30 @ $15.27
- Catalyst: Q2 beat-and-raise (revenue $20.7M +52.3% YoY, GAAP gross margin swung to
  +21.5% from −11.7%, FY26 guidance raised to $65–75M from $60–70M, backlog nearly
  doubled to $31M). Gap at open only +12.7% (Tuesday close $13.69 → $15.27 fill),
  smaller than the after-hours +18.3% print — a normal (not gap-and-go) entry.
- Stop: 7% trailing, initial trigger $14.13 (hwm $15.195)
- Target: 1st $17.56 (+15%) sell 1/3, 2nd $19.09 (+25%) sell 1/3, trail final 1/3
- Thesis: Beat+raise with an uncapped analyst ladder (consensus $23.33–23.75, both
  profit targets sit below it) and short float >18% into a low 13.8M float — a
  squeeze-eligible setup. Primary risk is the live $100M ATM into an 18%+ gap; not
  disqualifying (net cash, ~2yr runway, last raise 3.5mo old) but the thing to watch.
- Position: 30 sh = $458.10, 14.5% of Rocket's slice. Funded from pooled cash
  ($1,326.91 available) — no IWM trim needed.

---

## 2026-08-11 — FF STOPPED OUT + core rebalance check (market_close)

**FF exit**: 72 sh, entry $6.61 → trailing-stop fill **$6.44** (hwm $6.9715, trail 7%,
stop trigger $6.483495, filled 14:20:38 UTC, ~2.5 hrs after the 11:47 UTC entry). **P&L
−$12.24 (−2.57%)**. Reason for exit: stop hit, not a discretionary close — the 12:00 PM
ET earnings call apparently did not hold the base. Lesson: this was the P2 name (no
raise, no analyst coverage) flagged in premarket as the weaker of the two names; the
stop did its job cleanly, one session, small loss.

**Position review**: 0 satellites open after the FF stop — nothing else to review.

**Core rebalance check**: slice $3,167.34 (live portfolio_value $10,557.81 × 30%),
satellite value $0, 10% buffer $316.73 → target_core $2,850.61. IWM actual holding
**9.5031 sh** (not the "10" the `positions`/`portfolio_snapshot.py` display rounds
to — raw position pull confirms 9.5031) × $300.93 = **$2,859.77 — 0.29% of slice over
target, well within the 3% band.** No trade. **CORE REBALANCE, not a conviction
trade** — logged as a check, not an order.

**Day P&L**: FF realized −$12.24, IWM intraday unrealized +$9.03 → Rocket book
≈ −$3.21 on the day (**−0.10%**) vs **SPY −0.36%** today — Rocket beat SPY by ~0.26%
today, entirely because FF's small stop-loss was smaller than IWM's gain and both
beat the broad-market pullback. Since rebase (7/20), hand-built: Rocket **≈+4.30%**
vs SPY **+3.78%** (script-verified) → **Rocket vs SPY ≈+0.52%** (per lesson 22, the
`portfolio_state.md` auto figure mixes in Bull's P&L and is not trustworthy for
Rocket's own attribution).

---

## 2026-08-11 — FF BUY (market_open)

- Shares: 72 @ $6.61 avg fill ($475.92 cost, 15.0% of slice)
- Catalyst: Q2 earnings — revenue $78.7M (+120.6% YoY), GAAP net income $11.4M
  ($0.25/sh) vs a $14.2M loss a year ago, zero total debt. Reported after Monday's
  close; today is day one.
- Stop: 7% trailing, set at $6.11 (hwm $6.57 at time of order)
- Target: 1st $7.13 (+15%, sell 1/3) | 2nd $7.75 (+25%, sell 1/3) | trail final 1/3
- Thesis: Cleanest balance sheet on the board (zero debt) breaking to a new
  52-wk high on 1.5x avg volume within 15 min of the open, confirmed basing
  ~$6.55–6.60 after an opening spike to $6.96 — entered the 9:45 base, not the
  spike, per gap-and-go rule (20–35% gap). Risk: no analyst coverage, no forward
  raise (only qualitative "anticipates positive adj. EBITDA"), 12:00 PM ET call
  today is same-session event risk, CPI print tomorrow lands on day 2 of the hold.
- Skipped APEI (P1 in premarket research): round-tripped hard at the open — down
  1.3% on the day to $46.76 (vs. $53.50 premarket read), below both MA20/MA50 on
  just 0.2x avg volume. The soft EPS-guide risk flagged in research_log.md played
  out live; no gap-and-go base ever formed. Per "ONE satellite today, not two"
  (CPI tomorrow), FF was the only entry regardless.

## 2026-08-10 — IWM CORE REBALANCE (market_close) — fractional buy, band closed exactly

**Position review**: 0 satellites open — nothing to review. Core (IWM 9 sh) is the
only Rocket holding.

**Core rebalance check**: slice $3,164.97, satellite value $0, 10% buffer $316.50 →
target_core $2,848.47. IWM 9 sh @ $299.74 = $2,697.66 — **4.77% short of target,
outside the 3% band.** Bought fractional **0.5031 sh @ $299.74** (notional $150.81)
via `alpaca_client.py buy IWM 0.5031`. **CORE REBALANCE, not a conviction trade.**

- **Fill**: 0.5031 sh filled ~19:58 UTC. Position now **9.5031 sh, avg cost $293.26,
  market value $2,848.65** — landed within $0.18 of the $2,848.47 target. First
  fractional core rebalance to close the band exactly rather than leaving a
  whole-share remainder (contrast 8/07 and 8/03 entries, both blocked by
  share-granularity). Confirms lesson 15's fractional-order fix now works live.

**No satellite trades today** — no candidates worked this session; core-only day.

**Day P&L**: Rocket's book (IWM + notional cash, ≈ slice) **+0.39%** ($3,152.62 Fri
close → $3,164.97) vs **SPY −0.07%** today — IWM/small caps outperformed large caps.
Since rebase (7/20): Rocket **+4.40%** vs SPY **+4.12%** (**+0.28%**), chained forward
from the 8/07 weekly-review baseline (lesson 22 caveat still applies — this is a
hand-built proxy, not the raw `portfolio_snapshot.py` figure, though the two
currently agree since Rocket is ~100% IWM with no satellites live).

---

## 2026-08-07 — WEEK 32 SUMMARY (weekly review) — 1 satellite closed, 2 core rebalances

**Satellite trades**: 1 opened (CSTL 8/03), 1 closed (CSTL 8/06, stopped out).
**Win rate 0/1. P&L −$0.75 (−0.17%). R-multiple −0.02R** on $31.49 of planned risk —
a scratch, not a loss. **Core rebalances**: 2 (8/03 sell 1 IWM, 8/06 buy 1 IWM) — these
do not count against the 4-satellite or 5-trades/week caps.

**Week performance**: Rocket book $3,044.50 → $3,135.02 = **+2.97%** vs **SPY +3.51%**
(747.03 → 773.26). **Rocket vs SPY −0.54%.** IWM +3.56%.

**Attribution** — factor **+0.04%** (IWM − SPY was only +0.05%), cash drag **−0.49%**,
satellite **−0.13%**. **Real alpha −0.13%.** The week's underperformance was idle cash,
not stock selection.

⚠️ **The `portfolio_state.md` headline figures (−0.25% vs SPY) are WRONG and always have
been since the merge** — `portfolio_snapshot.py` derives Rocket's return from a fixed 30%
of the *shared* account, which is algebraically the whole account's return with Bull's
P&L included. The −0.54% above is hand-built from Rocket's own holdings and is the real
number. See `weekly_reviews/2026-W32.md` §5.

**Tooling changes shipped this session** (affect future orders):
- `alpaca_client.py buy/sell` now accept **fractional quantities**; trailing stops raise
  on fractional qty by design. The core can finally hit its rebalance target exactly.
  **UNTESTED against a live order — verify the `qty` in the first fill.**
- `smallcap_scanner.py` `Change %` column repaired (Finviz header rename).

---

## 2026-08-07 — NO TRADE (market_close) — no satellites to review, core in band

**Position review**: 0 satellites open — nothing to review. Core (IWM 9 sh) is the
only holding.

**Core rebalance check**: slice $3,152.62, satellite value $0, 10% buffer $315.26 →
target_core $2,837.36. IWM 9 sh @ $301.57 = $2,714.13 — **3.91% short of target,
outside the 3% band.** Per lesson 7a, only trade a breach if the nearest whole-share
move lands closer to target than doing nothing: buying 1 sh (@~$301.57) would push
IWM to $3,015.70, **5.66% over target** — a bigger deviation than the current 3.91%
short. **No trade** — share-granularity remainder, not actionable. Notional slice
cash $438.49 (13.9%), same known remainder flagged the last several sessions.

**Day P&L**: Rocket's book (IWM + notional cash) **+1.51%** ($3,105.58 → $3,152.62)
vs **SPY +0.66%** today — IWM itself moved +1.13% ($298.25→$301.61), small caps
outperforming large caps today; the extra lift in the slice figure reflects the
shared-account cash split, not incremental Rocket P&L. Since rebase (7/20): Rocket
+3.99% vs SPY +4.20% (**-0.21%**).

**No new trades placed today** — market_open found both ranked ideas (QNST, STLN)
disqualified and no fresh mover had a validated catalyst; no midday session ran;
market_close core rebalance is inside the actionable range (see above).

---

## 2026-08-07 — NO TRADE (market_open) — both ranked ideas disqualified at the open

**QNST (P1)** — extension gate essentially exhausted: intraday high $20.50 (+34.8%) vs the
$20.55 (35%) gate, and spot ($20.21) already above the $19.00 mean analyst target with no
revision confirmed. Base held (higher lows, strong relative volume) but risk/reward broken
— capped upside, full stop-out downside. Skipped.

**STLN (P2)** — premarket-flagged dilution risk (unverified, SEC 403'd) confirmed via
web search: active $15M ATM facility (424B5) on a company with a 0.1% EBITDA margin and
$41.1M cash. Same structural flaw that killed SOC and SVCO this month. Skipped.

**Fresh movers** (`unusual_volume`/`top_movers`) — none carried a validated catalyst;
declined to chase unvetted names late in the entry window. Full detail in session_notes.md
and research_log.md.

No positions opened or closed. Rocket unchanged: IWM 9 sh (core), 0 satellites.

---

## 2026-08-06 — CSTL trailing stop hit + core rebalance (market_close)

**CSTL — STOPPED OUT.** Trailing 7% stop filled intraday at **18:32 UTC (2:32 PM ET)**,
discovered at end-of-day sync (not caught live — no midday session ran today). Not a
market_close decision; the broker closed it automatically.
- Entry: 15 sh @ $29.99 (2026-08-03)
- Exit: **$29.94 on 2026-08-06** (stop: 7% trail off $31.73 high-water mark → trigger
  $29.5089, filled slightly better at $29.94)
- P&L: **-$0.75 (-0.17%)** — essentially breakeven, not a thesis failure
- Reason for exit: trailing stop, not a decision — the post-earnings pop's high-water
  mark ($31.73, set 8/03–8/04) pulled the 7% trail up with it, and today's session round-
  tripped through it. Catalyst (Q2 beat-and-raise) was never invalidated; this is the
  ordinary cost of a trailing stop giving back gains after a high print.
- Lesson: nothing actionable — stop worked exactly as designed, protected the post-pop
  high-water mark, exited at essentially cost. No open Rocket satellites remain (0/4).

**CORE REBALANCE — BUY IWM 1 sh.** CSTL's exit returned its proceeds to cash instead of
core per the same-session rule, opening a large gap: slice $3,105.58, satellite value
$0 (no open satellites), 10% buffer $310.56 → target_core $2,795.02. Pre-trade IWM (8 sh)
= $2,387.36 (13.1% short of target — outside the 3% band). Bought **1 sh @ $298.27**,
IWM now **9 sh, avg entry $292.90 ≈ $2,684**. Residual gap ~$111 (3.6% of slice) is a
whole-share rounding remainder, not further actionable — IWM trades in ~$298 increments
against a ~$111 gap, so 1 share is the closest achievable fit; buying a 2nd share would
overshoot to -6.1%. Notional slice cash after: ~$422 (13.6%), expected to normalize as
this residual works itself into future rebalances.

**Day P&L**: Rocket's total book (positions + notional cash) **-0.68%** ($3,126.82 →
$3,105.58) vs **SPY -0.15%** today — underperformance driven by the CSTL stop-out
(-1.38% intraday move that triggered the trail) plus IWM tracking slightly soft, not a
fresh problem. Since rebase (7/20): Rocket +2.44% vs SPY +3.59% (**-1.15%**), the widest
gap yet — consistent with the standing IWM-factor-drag note plus today's CSTL exit.

**No new trades placed today** beyond the stop-driven exit and its core rebalance —
market_open found all three ranked candidates disqualified; no midday session ran.

---

## 2026-08-05 — NO TRADE (market_close) — CSTL held, core in band

**CSTL position review**: 15 sh, entry $29.99, closed **$30.36 (+1.2% since entry)** but
**down from yesterday's $31.31 close (-3.0% on the day)** — a pullback off the post-earnings
pop, not a break. Still comfortably above entry and 9.3% clear of the $27.77 stop, MA50
$23.29 well below, week range $26.79–$31.18 (near the top, not breaking down). Catalyst
(Q2 beat-and-raise, guidance raise) is multi-day per the 8/03 entry thesis and confirmed
again 8/04 — no distribution signal (this is a single quiet red day, not fading on volume).
**Hold overnight.**

**Core rebalance**: IWM 8 sh = $2,400.40 vs target_core = slice $3,126.82 − CSTL $455.40 −
10% buffer $312.68 = $2,358.74. **1.33% over target — inside the 3% band. No trade.**
Notional slice cash $271.02 (8.67%), inside the 10% buffer.

**Day P&L**: Rocket's own positions (IWM + CSTL) **-0.99%** ($2,884.37 → $2,855.80) vs
**SPY -0.06%** today — underperformance driven by CSTL's pullback (-3.0%) plus IWM tracking
slightly softer than SPY, not a stock-specific problem. Since rebase (7/20): Rocket +3.14%
vs SPY +3.90% (**-0.76%**).

**No trades placed today** — market_open found all screened candidates disqualified, market
close found no exit or rebalance trigger. Flat session, no ntfy stops hit independently of
the scheduled EOD summary.

**Note**: portfolio_snapshot.py flags 12 sh NOW ($1,406) as unattributed — held at the broker
but absent from both Rocket's and Bull's trade logs. Not sized against or acted on; this is a
reconciliation gap for weekly_review, not a Rocket position.

---

## 2026-08-05 — NO TRADE (market_open) — both priority candidates disqualified

No fills or stops overnight. Cash unchanged at $430.37 pooled; Rocket notional cash
$261.41 (8.3% of $3,143.41 slice) — inside the 10% buffer, no action needed. IWM 8 sh
+ CSTL 15 sh unchanged, 91.7% invested. Checked both pre-market priorities plus fresh
scans (`unusual_volume`, `top_movers`); no candidate qualified.

- **APPS (Priority 1)** — hard-gated, lesson 15 for the third session running.
  Premarket plan set an explicit gate: 35% off the $9.51 Tuesday close = $12.84, no
  trade above it at decision time. Realized 9:45 AM tape: **$13.85–$13.95, +45.6% to
  +46.6%**, only 1% off the 52-week high. The gate was breached before the session even
  opened. **No entry.** Added to second-day watch (lesson 8) — valid continuation entry
  tomorrow if it closes strong on the print.
- **FTK (Priority 2)** — no entry, three independent reasons. Volume is only 0.4x avg
  (167k vs 361k avg) on a +29% move — the opposite of the >1.5x confirmation lesson 10
  requires. Market cap still returns `$0M`/unverified from the scanner (flagged
  premarket, never cleared). And the 10:00 AM ET earnings call was 15 minutes away at
  decision time — entering would mean holding through a live unscheduled binary.
- **TBI (fresh find, top_movers)** — +20.8–26.8%, inside the gap-and-go band, but avg
  daily volume 184k fails the 300k universe minimum outright. Disqualified on liquidity
  before any catalyst check.
- **AMPX / KODK** — unchanged from premarket, both remain watch-only (uncleared
  dilution flag on AMPX; unverified catalyst on KODK).
- **Result**: flat session, no trades placed. Per Portfolio Construction rule 7, "no
  qualifying catalyst" means hold IWM, not go flat — Rocket is already ~92% invested
  via core + CSTL, so no action was needed to stay compliant. No notification sent
  (flat session, no stops hit).

---

## 2026-08-04 — NO TRADE (market_open) — all four candidates disqualified

No fills or stops overnight. Cash unchanged at $430.37 pooled / ~$253 Rocket notional.
IWM core + CSTL satellite unchanged, 91.6% invested. Checked both pre-market priorities
plus fresh scans; every candidate failed on its own numbers.

- **AMRC (Priority 1)** — hard-gated. Pre-market plan set an explicit gate: gap >35% off
  the $22.73 Monday close (= $30.69) means wait for second-day entry, not chase. Raw 5-min
  bars show the actual **opening print was $31.93 = +40.5%**, breaching the gate before
  the first bar even closed. It then faded to a $28.97 low by 9:40 on ~443k shares (84% of
  full-day avg volume in 15 minutes) — high-volume chop after an over-extended gap, not a
  base. **No entry.** Added to second-day watch: if it closes strong today, tomorrow's open
  or first 10-min base is a valid entry per the second-day continuation rule.
- **BLZE (Priority 2)** — same failure mode, worse. Opened $20.13 (+29.1%, inside the
  gap-and-go band) but kept climbing through the first 15 minutes to a $23.99 high, last
  ~$23.54 = **+51.0%** off the $15.59 prior close — the *current* move is now more than 35%
  even though the opening print was not. Rule 2's "too extended, do not chase" applies to
  the state of the tape at decision time, not just the open tick. Combined with the known
  CoreWeave-warrant dilution overhang (research_log.md), this is a clean skip. Added to
  second-day watch, dilution caveat carries forward.
- **XGN (fresh find)** — Exagen Q2 2026 beat: revenue $19.94M vs $17.81M est (+16% YoY,
  record), EPS -$0.13 vs -$0.19 est, gap +32.7–34.6% (inside the gap-and-go band, unlike
  AMRC/BLZE). Real catalyst, but **fails the hard universe gate**: avg daily volume 229k,
  under the 300k minimum in CLAUDE.md's Investment Universe rule. Disqualified regardless
  of catalyst quality — thin-float healthcare name, no exception made.
- **BWEN** — appeared on both `unusual_volume` and `top_movers` (+14–15%, 3.4–3.6x RelVol),
  same overlap signature that found AMRC pre-market. Checked: **no catalyst**. Q2 earnings
  aren't until 8/11; the only recent news is a May wind-market exit, already stale. Rule 1
  (no catalyst = no trade) applies. Skip.
- **Result**: flat session, no trades placed. Per Portfolio Construction rule 7, "no
  qualifying catalyst" means hold IWM, not go flat — Rocket is already ~92% invested via
  core + CSTL, so no action was needed to stay compliant. No notification sent (flat
  session, no stops hit).

---

## 2026-08-03 — IWM CORE REBALANCE (market_close) — SELL 1 sh

- **Shares**: sold 1 @ ~$296.30 (filled 19:58:49 UTC), IWM position now 8 sh (avg cost
  basis unchanged $292.28)
- **Catalyst**: N/A — core rebalance, not a satellite trade. Satellites now hold CSTL
  (15 sh, opened this session at market_open, ~$456.60). target_core = slice − satellite
  − 10% buffer = $3,075.03 − $456.60 − $307.50 = $2,310.93. Pre-trade IWM value was
  9 sh × $296.33 ≈ $2,666.97, **11.6% over** target (band is 3%). Post-trade 8 sh ×
  $296.30 ≈ $2,370.64, **1.9% over** target — within band. Selling 2 sh would have landed
  7.7% under, a worse miss, so 1 share was the correct whole-share fix (lesson 7a).
- **Stop**: NONE by design (core sleeve).
- **Does not count** against the 4-satellite cap or 5-trades/week cap.
- **Result**: Rocket now 8 sh IWM + CSTL (15 sh) satellite. Cash breach from premarket
  is resolved by the CSTL entry; this trade brings core back inside the rebalance band.

---

## 2026-08-03 — CSTL BUY (market_open) — Satellite #1

- **Shares**: 15 @ $29.99 (filled 13:51:42 UTC / 9:51 AM ET)
- **Catalyst**: Q2 2026 earnings beat-and-raise (reported 7/30): revenue $103.5M
  (+20% YoY), FY26 guidance raised $345–355M → $365–375M, core test volume +32% YoY,
  guided to positive Adjusted EBITDA Q3/Q4/FY26. Research log had this on ice since
  it closed 7/31 at $28.00, below its own $28.60 reclaim trigger — today it broke
  the trigger cleanly on ~3x 20-min volume (84,035 sh vs ~27,500 expected), price
  action monotonically higher through the 9:30–9:50 base (28.37 → 28.31 → 29.36 →
  29.94), no fade.
- **Dilution check** (run before entry, per standing rule): SEC EDGAR filings for
  CIK 0001447362 show no S-3/S-1/424B since a Feb 2024 shelf — clears.
- **Stop**: 7% trailing, placed immediately, hwm $29.86, initial stop $27.7698
- **Targets**: 1st 1/3 at +15% ≈ $34.49 | 2nd 1/3 at +25% ≈ $37.49 | trail final 1/3
- **Size**: 15 sh = $449.85 (14.6% of Rocket's $3,067 slice, under the 15%/$460 cap)
- **Thesis**: real earnings catalyst already validated over two prior sessions: today
  is a technical confirmation entry (base reclaim), not a fresh-news chase. Sector
  headwind noted — small-cap healthcare has been the weakest group this week — but
  this is an idiosyncratic guidance raise, not a sympathy bounce.
- **Skipped AMCX** same session: spiked to $11.50 on the open then fully round-tripped
  to $11.19–11.25 by 9:45–9:50 on only ~1.4x volume (61,439 sh vs ~44,100 expected) —
  a fade, not a base. Does not meet the >1.5x-volume hold-above-$10.83 entry rule as
  written. Watching for a cleaner base later in the week per the missed-catalyst rule.
- **REPL**: still no FDA decision confirmed as of this session; stayed flat per the
  standing no-entry-through-a-binary rule.

---

## 2026-07-31 — IWM CORE REBALANCE (market_close) — SELL 1 sh

- **Shares**: sold 1 @ $291.11 (filled 19:58:57 UTC), IWM position now 9 sh (avg cost
  basis unchanged $292.31)
- **Catalyst**: N/A — core rebalance, not a satellite trade. No satellites held (0
  open), so target_core = slice − 0 − 10% buffer = $3,043.69 − $304.37 = $2,739.32.
  Pre-trade IWM value was 10 sh × $291.09 = $2,910.90, **5.65% over** target (band is
  3%). Post-trade 9 sh × $291.11 ≈ $2,619.99, **3.92% under** target — closer to
  target than staying at 10 sh, so the trim was taken per lesson 7a (only skip a
  band-breach fix if the nearest whole-share trade would overshoot *worse* than doing
  nothing; here it doesn't).
- **Stop**: NONE by design (core sleeve).
- **Does not count** against the 4-satellite cap or 5-trades/week cap.
- **Result**: Rocket now 9 sh IWM, no satellites. Whole-share granularity (1 sh ≈
  9.6% of slice) keeps causing this back-and-forth — same open thread as 7/28 and
  7/30, still worth a fractional-order fix at weekly_review.

---

## 2026-07-31 — IWM BUY (Core sleeve — not a satellite)

- **Shares**: 1 @ ~$289.64 (filled ~9:06 AM ET), IWM position now 10 sh (avg $292.31)
- **Catalyst**: N/A — core rebalance, not a satellite trade. Cures the cash breach: no
  premarket research ran today (research_log.md's watchlist is stale from 7/30), so
  market_open validated the two carryover names inline instead:
  - **CMCO** — real Q1 FY27 beat + 28.1% short float, but today -4.9% on 0.2x avg volume
    (drifting down on no volume, not a base). No entry.
  - **BOOM** — beat-and-raise catalyst still real, but flat today (+0.0%) on 0.1x avg
    volume, below MA50, 1-month move 0%. Dead. No entry.
  - Fresh scan (`unusual_volume` + `top_movers`) cross-referenced for names appearing on
    both: **JFB** (+13.5%, business-combination "momentum update" is not new dated news,
    plus a 1395% short-float reading that is almost certainly bad data — same red-flag
    profile as the DFNS hard-skip precedent) and **CAPR** (+4.8% but -81% over the last
    month, -37% over 5 days — a dead-cat bounce inside a freefall, no catalyst, skip).
  - **REPL** +100–130% on a real catalyst (FDA adcomm 10-3 favorable vote 7/30, PDUFA
    Aug 2) — but already 5x+ the 20% chase limit with a binary FDA decision imminent.
    Per lesson 8, added to watchlist for a pullback/consolidation entry, not tradeable
    today at any size.
  - No satellite confirmed → per CLAUDE.md Portfolio Construction rule 7 ("no qualifying
    catalyst means hold IWM, not go flat") and the cash-buffer rule (>10% cash requires
    a written bearish thesis, none exists), bought 1 more IWM share.
- **Stop**: NONE by design (core sleeve).
- **Does not count** against the 4-satellite cap or 5-trades/week cap.
- **Result**: Rocket slice ~13.9% cash pre-trade → ~4.3% post-trade. Rocket now 10 sh
  IWM, no satellites.

---

## 2026-06-05 — MRLN CLOSED (+0.033% account)

**ROCKET'S FIRST TRADE** — ENTRY @ $8.88, EXIT $8.90

### ENTRY (9:50 AM)
- **Shares**: 1,670 @ $8.88
- **Catalyst**: USSOCOM C-130J autonomy Critical Design Review completion (announced June 4 after-hours). Major defense milestone advancing Merlin's AI-powered autonomy stack from design to aircraft integration phase. $100M+ IDIQ contract ceiling value.
- **Entry rationale**: Second-day continuation after +32.71% after-hours gap on real catalyst. Entry zone $8.54-$10.44 (within 10% of $9.49 after-hours close). Filled at $8.88 with 2.4x avg volume confirmation. Aerospace & Defense, $867M mcap (in-universe).
- **Stop**: 7% trailing (~$8.26 initial)
- **Targets**:
  - 1st third @ $10.21 (+15%)
  - 2nd third @ $11.10 (+25%)
  - Trail final third with 7% stop
- **Position size**: $14,830 (14.8% of account)
- **Risk**: $1,044 (1.05% of account)
- **Thesis**: Defense tech autonomy program milestone with USSOCOM. Second-day entry on confirmed catalyst with strong volume. Low float aerospace name with analyst PT $13 (strong_buy). Risk = profit-taking after big move, but catalyst quality high and volume confirmed conviction.

### EXIT (12:09 PM ET / 16:09:52 UTC)
- **Exit price**: $8.90 (filled via Alpaca)
- **P&L**: +$33.40 (+0.23% on position, +0.033% on account)
- **Intraday action**: MRLN hit $10.25 high (+15.4% from entry, reached first profit target), pulled back to $8.31 low (just above $8.26 stop), then recovered to $9.10 close
- **Exit reason**: Position closed at $8.90 during afternoon pullback. Stop not hit ($8.26), but position exited during volatility. No manual exit record captured in real-time.
- **Outcome**: PROFITABLE but small (+$33.40). Thesis validated (defense catalyst was real, stock moved +15% intraday and closed +22% on day at $9.10), but exited too early during midday chop at $8.90 instead of holding through close ($9.10) or first target ($10.21). Lesson: Trail stop caught downside volatility, but position closed prematurely.

---

## 2026-07-30 — IWM CORE REBALANCE (market_close) — sell-then-rebuy due to tooling error

**Intent**: rebalance check at market_close found IWM 10 sh = $2,926.90, **6.5% over**
target core (90% of $3,032.74 slice, 0 satellites = $2,729.47). Plan: sell 1 share to
land closer to target (9 sh = $2,635, ~3.1% under — the nearest achievable given
whole-share granularity, same tradeoff as lesson 7a).

**Execution error**: ran `alpaca_client.py close IWM --qty 1`. The `close` command has
no `--qty` support — it always calls `DELETE /v2/positions/{symbol}`, which liquidates
the *entire* position regardless of any trailing flag. Order filled for the full 10 sh
(sell, ~$292.69), leaving Rocket's core at **0 sh / 0% invested** for a few minutes —
an unintended full-liquidation, not a 1-share trim.

**Correction**: immediately bought back 9 sh via `alpaca_client.py buy IWM 9` (correct
command for exact quantities), filled ~$292.79. Net result matches the original intent
(9 sh core, ~3.1% under target) but took two round-trip orders instead of one partial sell.

**Stop**: NONE by design (core sleeve).
**Does not count** against the 4-satellite cap or 5-trades/week cap.
**Lesson logged** in lessons_learned.md: use `sell SYMBOL QTY` for partial reductions,
never `close` (full-liquidation only, ignores extra flags silently).

---

## 2026-07-30 — IWM BUY (Core sleeve — not a satellite)

- **Shares**: 1 @ $291.49 (filled ~9:51 AM ET), IWM position now 10 sh
- **Catalyst**: N/A — core rebalance. Cures the cash breach flagged 3 consecutive
  premarket sessions (7/28, 7/29, 7/30): pooled cash had drifted to 13.1% of slice
  (no written bearish thesis), driven down further overnight when Bull bought SCHW
  and consumed most of the shared buffer. Per the premarket plan's explicit fallback
  ("if BOOM does not confirm → buy 1 IWM share"), executed after BOOM failed its base.
- **Satellite candidates rejected today** (see research_log.md for full detail):
  - **BOOM** — failed the required 9:45-9:50 base. Real 5-min bars (yfinance) showed
    a spike to $7.37 at the open (already brushing the >35% ceiling), fading on
    declining volume each bar, then a break BELOW the $6.40 confirmation level to a
    $6.27 low on rising (distribution) volume in the 9:45 bar. Not a valid entry —
    correctly stood aside per lesson "price without volume [holding] = distribution."
  - **CMCO** — fresh name, +33% on a real Q1 FY27 earnings beat (EPS $0.61 vs $0.27
    est) with 28.1% short float (squeeze fuel). But real intraday data showed a spike
    to +42% at the open (past the 35% ceiling) fading hard on declining volume, AND a
    10:00 AM ET earnings call still ahead — a live binary. Skipped; watch post-call
    and tomorrow for a cleaner second-day setup.
  - **XRX** — +24-25% on a genuine Q2 earnings beat (EPS $0.38 vs $0.03), but prior
    close was $2.64 — this is a sub-$3 stock crossing the floor only today (the exact
    "sub-$3 trap" the rules exist to avoid), AND intraday high $3.78 was already a
    +43% gap (past the 35% ceiling). Skipped on both universe and chase-limit grounds.
- **Stop**: NONE by design (core sleeve, see 7/28 entry below).
- **Does not count** against the 4-satellite cap or 5-trades/week cap.
- **Result**: cash breach cured — pooled cash $397.09 (13.1% implied via slice math)
  → $105.68 (~3.5% of slice) after the buy. Rocket now 10 sh IWM, no satellites.

---

## 2026-07-28 — IWM BUY (Core sleeve — not a satellite)

- **Shares**: 9 @ $291.50 (filled)
- **Cost basis**: $2,623.50 (~86.4% of Rocket's $3,037.22 allocated slice)
- **Catalyst**: N/A — this is the core/benchmark sleeve, not a catalyst trade. Per
  CLAUDE.md Portfolio Construction (adopted 2026-07-27), Rocket's default resting
  state is ~100% invested via IWM, not cash. Rocket had been flat 0 positions /
  ~100% cash with no written bearish thesis, violating the mandate.
- **Stop**: NONE by design. Backtested 1993-2026: buy-and-hold beats every trailing-stop
  configuration on the index (10.73% CAGR vs 7.98-8.48% stopped). Satellites keep 7% stops;
  the core does not.
- **Does not count** against the 4-satellite position cap or 5-trades/week cap.
- **Thesis**: Establish the benchmark-tracking core so idle cash stops acting as an
  unhedged short against equity drift. Attribution note: IWM is a small-cap factor bet
  vs the SPY benchmark — weekly_review must split IWM beta from stock-picking skill,
  not book factor drift as alpha.
- **Remaining slice buffer**: ~$413 (13.6%) left for a satellite (TRAX conditional
  reclaim watch) or operating buffer.

---

## 2026-06-16 — CAMP ENTRY — [SUPERSEDED 2026-07-27 — ORPHANED BY ACCOUNT MERGE]

> **SUPERSEDED.** CAMP is not held on the current shared account and never was.
> This position lived on Rocket's pre-merge account. See the correction entry
> dated 2026-07-27 below. Retained for audit trail only.

**ROCKET'S SECOND TRADE** — ENTRY @ $4.85

### ENTRY (9:45 AM ET)
- **Shares**: 3,093 @ $4.85
- **Catalyst**: JPMorgan upgraded CAMP from Neutral to Overweight with PT $9 (from $5) on CMP-002 (SYNGAP1-related disorder) probability-adjusted upside. Leerink also raised PT to $9 on CMP-002 GLP tox progress, IND filing targeted H2 2026. Two analyst actions clustering = fresh institutional attention on small cap biotech (catalyst type: analyst upgrade).
- **Entry rationale**: Gap-and-go setup. Pre-market +10.4% gap under 20% chase limit. Entry at 9:45 AM on confirmed 10-min base ($4.85) with 2.1x avg volume (316k vs 78k avg). $252M mcap (in-universe), NASDAQ clinical-stage biotech, price >$3, low float (26.5M shares). Fresh same-day catalyst (Jun 16).
- **Stop**: 7% trailing stop set immediately (~$4.51 initial)
- **Targets**:
  - 1st third @ $5.58 (+15%)
  - 2nd third @ $6.06 (+25%)
  - Trail final third with 7% stop
- **Position size**: $15,001 (15.0% of account, max position cap)
- **Risk**: $1,052 (1.05% of account)
- **Thesis**: Fresh dual-analyst PT raises (JPMorgan and Leerink) on clinical-stage biotech with CMP-002 (SYNGAP1 disorder) advancing to IND filing H2 2026. Analyst clustering on small cap = institutional attention catalyst. Entry gap (+10.4%) under chase limit with strong volume confirmation (2.1x avg). Low float (26.5M) supports price movement. Risk = no near-term binary (CMP-002 not in clinic until H2 2026), clinical-stage (no revenue), FOMC tomorrow adds event risk. Entry discipline followed: gap-and-go base, volume >1.5x, fresh catalyst.

### EXIT — UNRECOVERABLE (recorded 2026-07-24 weekly review)
- **Status**: CLOSED, but exit price/date/reason cannot be recovered.
- **Backfill attempt (2026-07-24)**: Queried Alpaca closed-order history for the live
  shared account. CAMP does not appear — the only closed orders on the shared account
  are Bull's (KO, V, GOOGL, HSY, COST, JPM), oldest 2026-05-05. CAMP was traded on
  Rocket's original standalone paper account, which was dissolved in the 2026-07-20 merge
  with Bull. That account's order history is gone; there is no API path to recover the fill.
- **Resolution**: Treat CAMP as closed at an unknown price with unknown P&L. It is NOT a
  live position (confirmed absent from portfolio_snapshot.py). This entry is closed for
  bookkeeping. Do not report CAMP as open again.
- **Root cause / prevention**: Exit was never logged in real time (see lessons_learned.md
  item 9). Standing rule reinforced: every close_position call must be paired with a
  same-session trade_log.md exit entry.


---

## 2026-07-27 — BOOK CORRECTION — CAMP orphaned by the account merge

**Correcting entry.** Posted after reconciling this log against the shared Alpaca
account's filled-order history.

Rocket's book carried CAMP (3,093 sh @ $4.85, entered 2026-06-16) as an open position.
It is not held on the shared account, and **the shared account has no CAMP orders in
its entire fill history** — the position was opened on Rocket's own pre-merge account,
which is no longer the account Rocket trades.

**Disposition: unknown.** Rocket cannot determine the exit price or date, because the
account holding it is not the account it now reads. It may still be open on the old
account, or have been stopped out. Final P&L is therefore **unrecorded**, and this
trade is excluded from win-rate and R-multiple statistics rather than being assumed
a win or a loss.

**Impact**: Rocket believed it held a ~$15k position it does not have. Any sizing or
exposure calculation trusting the book was overstating deployed capital.

**Lesson**: an account migration must be treated as a reconciliation event. Positions
do not follow the agent — open positions must be explicitly closed out or transferred
in the book at the moment the account changes, or they become permanent phantoms.

---

## 2026-08-17 — ETON BUY (market_open) — Satellite #2

- **Shares**: 7 @ $60.65 (filled ~13:47 UTC / 9:47 AM ET)
- **Catalyst**: Q2 earnings beat-and-raise reported 8/13 — EPS $0.35 vs $0.12, revenue
  $37.59M vs $27.66M (+99% YoY), adj EBITDA margin 43% from 16%, FY26 raised to
  "exceed $145M" (from $120M+). Friday closed +44.3% at 86% of range on 4.6x volume.
  **Second-day continuation entry** per lesson 2/rule 3 (gapped >25%, closed far above
  midpoint) — today's open is the entry, not a fresh spike chase.
- **Gate checks at entry**: opening range from premarket $59.33 through the 9:45–9:50
  window stayed inside ~2% of price (well under the 10% rule-2a ceiling), price
  climbing steadily into the print with no whipsaw — a clean base, not a fade
  (rule 2b). Volume pace ~24% of ADV inside the first 15 minutes, consistent with a
  confirming surge once annualized against normal opening-minute pace.
- **Hard no-chase ceiling**: $60.80, derived from the $2B market-cap lid at 28.6M
  shares out (rule 13) — a +15% target only clears $2B if entry ≤ $60.80. Filled at
  $60.65, inside the ceiling by $0.15.
- **Analyst ladder**: dated post-print consensus $71.00 (4 analysts, H.C. Wainwright
  $70 and Craig-Hallum $76 both raised after the print) — clears rule 11.
- **Dilution check**: EDGAR shows no S-3/424B5/S-1 in ETON's recent filing history;
  operating CF +$15.1M, FCF +$3.3M, cash $26.8M vs debt $29.0M — cleanest dilution
  profile screened to date (rule 8).
- **Short float**: 6.7% — below the 15% squeeze bar, sized normally, no squeeze kicker.
- **Stop**: 7% trailing, placed immediately, hwm $60.475, initial stop $56.24
- **Targets**: sell 4 sh at $68.23 (+15%), trail the remaining 3 sh — **no +25% target
  set**. $74.16 fails both the $71 consensus and the $2.12B cap lid (rule 13), so the
  second rung is capped; this is a one-rung name.
- **Size**: 7 sh = $424.55 (13.4% of Rocket's $3,158 slice) — cap-bound (max 7 vs
  risk-based 11), risk ≈$30.87 (0.98% of allocated equity)
- **Risk / what kills it**: (1) the capped upper rung caps expected payoff versus a
  normal setup; (2) unresolved insider Form 4/144 activity (8/4, 6/23–6/26) — likely
  routine but not verified; (3) open through Wednesday 8/19 2:00 PM FOMC minutes;
  (4) no squeeze fuel at 6.7% short float.
- **Slot budget note**: this fills the one Mon/Tue satellite slot per the W33-review
  standing call — OABI (Tuesday's second-day setup) is deferred to Thu 8/20 or Fri
  8/21 per the research log.

---

## 2026-08-17 — CORE REBALANCE, IWM SELL (market_close)

- Sold 1.6503 sh IWM @ $304.04 = $501.68, filled 19:58:57 UTC.
- Reason: post-ETON-entry IWM had drifted to $2,431.04 (8 sh), 15.9% of slice over
  target and well outside the 3% band. Shared account $10,479.31 → slice $3,143.79,
  satellite value (ETON $431.69 + OMER $468.18) $899.87, 10% buffer $314.38 →
  target_core $1,929.54. New IWM qty ≈6.3497 sh ≈ $1,930.36 — within $0.82 of target.
- Not a conviction trade — core rebalance only.


## 2026-10-19 — IWM — SELL (CORE REBALANCE: core funding for REPL, TXG, NEO, DK, NSIT)
- Sold 5.2 IWM @ ~$271.3 (~$1,411) to fund the five satellite entries below. Not an exit.

## 2026-10-19 — REPL ENTRY + TXG ENTRY + NEO ENTRY + DK ENTRY + NSIT ENTRY (satellite buys, first rank → judge entries)
All: 25% trailing stop placed after fill. No targets; exits on stop, thesis break, or weekly rank > 25. Logged in candidate ledger.
- REPL: 32 @ $10.99 (rank 1, Healthcare) — RP1 melanoma; FDA resubmission outcome still not verified in search, watch for 424B takedown off the S-3ASR. Stop ~$8.24.
- TXG: 5 @ $69.59 (rank 3, Healthcare) — Q2 beat + raised FY outlook. Stop ~$52.19. Q3 on 11/04.
- NEO: 21 @ $16.83 (rank 4, Healthcare) — Q2 beat + raised guide. Stop ~$12.62. ⚠️ Earnings 10/27–28.
- DK: 4 @ $79.18 (rank 8, Energy) — refining margins / Brent blockade. Stop ~$59.39. Q3 11/06.
- NSIT: 2 @ $162.53 (rank 9, Tech) — Q2 beat, FY26 EPS guide raised. Stop ~$121.90. Earnings 10/29 or 11/05.
- Total ≈ $1,693 ≈ 56% of slice → clears the 50% floor. 5 of 5 weekly entries used.

## 2026-10-19 — CORE REBALANCE, IWM SELL (market_close)
- Sold 1.06 sh IWM @ ~$271 (~$287), market order placed 19:58 UTC.
- Reason: satellites $1,673 (56% of $2,979 slice) → target_core ≈ $1,008 vs IWM $1,295, 9.6% over, outside 3% band. Rebuilds the 10% buffer. Not a conviction trade.

## 2026-10-20 — market_close: no trades
- Held all 5 satellites. Satellites 56.8% of slice (floor met); IWM $1,024 vs target ≈ $999, inside 3% band → no rebalance.
- ⚠️ HPE ($841) and STT ($833) UNATTRIBUTED at broker (in neither log, both have trailing stops). Not touched; ownership unresolved.

## 2026-10-21 — market_close: no trades
- Held all 5 satellites (DK, NEO, NSIT, REPL, TXG), 57.5% of slice (floor met). IWM $1,027 vs target ≈ $998, 0.9% over → inside 3% band, no rebalance.
- ⚠️ HPE and STT still UNATTRIBUTED at broker (neither log). Not touched.

## 2026-10-22 — market_close: no trades
- Held all 5 satellites (DK, NEO, NSIT, REPL, TXG), 57.0% of slice (floor met). IWM $1,028 vs target ≈ $995, 1.1% over → inside 3% band, no rebalance.
- ⚠️ HPE and STT still UNATTRIBUTED at broker (neither log). Not touched.

## 2026-10-23 — market_close: no trades
- Held all 5 satellites (DK, NEO, NSIT, REPL, TXG), 56.9% of slice (floor met). IWM $1,025 vs target ≈ $1,002, 0.8% over → inside 3% band, no rebalance.
- ⚠️ HPE and STT still UNATTRIBUTED at broker (neither log). Not touched.

## 2026-10-26 — DK SELL (rank decay 75 > 25)
- 4 sh sold at market (~$77); 25% trailing stop cancelled first. Entry $79.18 → ≈ -2.6%. Lesson: a refiner is short crude (strategy.md TESTING).

## 2026-10-26 — CORE FUNDING — IWM SELL for QMCO/GTLB/CLDT
- Sold 1.75 sh IWM @ ~$276.7 (≈$484). No stop on IWM.

## 2026-10-26 — QMCO BUY
- Shares: 20 @ ~$17.53 | Rank 5 (score 0.994) | Sector: Tech hardware
- Catalyst / story: turnaround after debt-to-equity conversion; short interest 59.6% squeeze flag. CFO terminated 10/09 is a flag, not a veto.
- Stop: 25% trailing (~$13.15). Exits on stop, thesis break, or weekly rank > 25. Earnings 11/09.
- Thesis: Top-5 momentum with repaired balance sheet, no fresh dilution. Break = restatement/NT 10-Q/equity raise.

## 2026-10-26 — GTLB BUY
- Shares: 6 @ ~$56.75 | Rank 17 (score 0.978) | Sector: Tech
- Catalyst / story: Q2 beat and raised FY guide (9/01). Earnings 12/01.
- Stop: 25% trailing (~$42.56). Exits on stop, thesis break, or weekly rank > 25.
- Thesis: Strong momentum, no fresh dilution. Break = guide cut or AI-disruption hit to seats.

## 2026-10-26 — CLDT BUY
- Shares: 25 @ ~$14.30 | Rank 25 (score 0.966) | Sector: REIT/Lodging
- Catalyst / story: none; pure rank. Earnings 11/04-05 (outside 5-td gate).
- Stop: 25% trailing (~$10.72). Exits on stop, thesis break, or weekly rank > 25 (sits at the edge).
- Thesis: Low-vol momentum REIT filling the only non-HC/non-Tech slot. Break = RevPAR guide cut, dividend cut, equity issuance.

## 2026-10-26 — CORE REBALANCE, IWM SELL (market_close)
- Sold 1.16 sh IWM @ $276.85 (~$321), filled. Satellites $2,541 (82.7% of $3,071 slice) → target_core ≈ $223 vs IWM $544, 10.5% over → outside 3% band. Not a conviction trade.
- Satellite floor met. HPE/STT still UNATTRIBUTED at broker; not touched. NEO earnings 10/27–28 held (stop in place).

## 2026-10-27 — CORE FUNDING — IWM SELL for KELYA
- Sold 0.2 IWM (~$55) at market; Rocket's 10% cash buffer (~$306) covered the rest of the ~$361 cost. IWM now ≈0.606 sh.

## 2026-10-27 — KELYA BUY
- Shares: 22 @ $16.41 (prior settled close $16.58; -1.0%)
- Rank at pick: 25 (score 0.966) | Sector: Staffing/Industrials
- Catalyst / story: none fresh; rank-only. FCF turnaround, dividend payer. DE incorporated, no S-1/S-3, no going concern. Earnings 11/05 (7 td).
- Stop: 25% trailing (~$12.31). No targets; exits on stop, thesis break, or weekly rank > 25 (sits at the edge)
- Thesis: Staffing turnaround with FY25 FCF 6x prior year. Only eligible ≤25 name with sector room; no news red flags this morning.

## 2026-10-27 — market_close: no trades
- Held all 8 satellites (CLDT, GTLB, KELYA, NEO, NSIT, QMCO, REPL, TXG), 95.3% of slice (floor met). IWM $170 vs target ≈ $192, inside 3% band → no rebalance.
- ⚠️ HPE and STT still UNATTRIBUTED at broker (neither log). Not touched.

## 2026-10-28 — CORE REBALANCE, IWM SELL (market_close)
- Sold all 0.6063 sh IWM (~$170) at market. Satellites $3,155 (99.0% of $3,187 slice) → target_core ≈ -$287 (satellites grew past slice-less-buffer) vs IWM $170, outside 3% band. Rebuilds cash buffer. Not a conviction trade.
- No satellite exits today; all 8 held with stops (CLDT, GTLB, KELYA, NEO, NSIT, QMCO, REPL, TXG). Floor met.
- ⚠️ HPE and STT still UNATTRIBUTED at broker (neither log). Not touched.

## 2026-10-29 — market_close: no trades
- Held all 8 satellites (CLDT, GTLB, KELYA, NEO, NSIT, QMCO, REPL, TXG), 101.8% of slice (floor met). IWM 0, target_core negative → no rebalance.
- ⚠️ HPE and STT still UNATTRIBUTED at broker (neither log). Not touched.

## 2026-10-30 — market_close: no trades
- Held all 8 satellites (CLDT, GTLB, KELYA, NEO, NSIT, QMCO, REPL, TXG), 101.6% of slice (floor met). IWM 0, target_core negative → no rebalance. Rocket -4.52% vs IWM -1.69% today.
- ⚠️ HPE and STT still UNATTRIBUTED at broker (neither log). Not touched.

## 2026-11-02 — NEO SELL + KELYA SELL (rank decay at W44 review)
- NEO 21 and KELYA 22 sold at market ~9:45 ET (NEO ~$17.12, KELYA ~$16.51). Trailing stops cancelled first. Ranks 27 and 26 > 25.
- Proceeds fund the OABI and CAKE buys, so no IWM funding sale was needed.

## 2026-11-02 — OABI BUY
- Shares: 70 @ $5.08
- Rank at pick: 3 | Sector: Healthcare
- Catalyst / story: pure rank (6-1 +256%). 10-Q read: no substantial doubt, $64.2M cash, ATM undrawn. DE incorporated. Q3 revenue miss held.
- Stop: 25% trailing (~$3.81). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Top-3 momentum, with the Q3 print absorbed and the earnings gate clear. Antibody-discovery royalty revenue is lumpy, so one miss is not a guide cut.

## 2026-11-02 — CAKE BUY
- Shares: 3 @ $117.25 (prior settled close $112.64, +4.1% at the fill)
- Rank at pick: 15 | Sector: Consumer Cyclical
- Catalyst / story: Q3 comps +15.2%, revenue +14% (10/27 print), a beat. Rank 15 is inside the 9–25 promote range.
- Stop: 25% trailing (~$87.94). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Strong comps, with the stock recovering after the post-print dip. Short interest is 40%, a squeeze flag. Form 144/4 insider sales are a note, not a veto.

## 2026-11-02 — TXG SELL (25% trailing stop fired)
- 5 @ $65.91 (entry $69.59, 10/19; hwm $87.82). Filled 10:51 ET. -5.3% vs entry. Slot reopened.

## 2026-11-02 — CDNA BUY (midday slot refill)
- Shares: 4 @ $86.10 (prior settled close ~$87.41 on 10/30; -1.5%)
- Rank at pick: 6 | Sector: Healthcare (HC now OABI + CDNA = 2 of 3)
- Catalyst / story: Q3 (10/29) rev $139M +39%, third straight guide raise ($520-530M), GAAP NI $19M. Earnings passed, no dilution seen. Earlier HC-cap veto lapsed with TXG/NEO gone.
- Stop: 25% trailing (~$64.5). Exits on stop, thesis break, or weekly rank > 25.

## 2026-11-02 — market_close: no trades
- Held all 8 satellites (CAKE, CDNA, CLDT, GTLB, NSIT, OABI, QMCO, REPL), 102.1% of slice (floor met). IWM 0, target_core negative → no rebalance.
- ⚠️ STT still UNATTRIBUTED at broker (neither log). Not touched.

## 2026-11-03 — midday: no trades
- All 8 satellites (CAKE, CDNA, CLDT, GTLB, NSIT, OABI, QMCO, REPL) hold live 25% trailing stops; none fired. No slot opened, so no refill.
- News check (GTLB, CAKE, REPL, OABI searched; results stale, nothing dated today): no dilution, going-concern, guidance-cut or takeover found. No thesis break.
- ⚠️ STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-03 — market_close: no trades
- Held all 8 satellites (CAKE, CDNA, CLDT, GTLB, NSIT, OABI, QMCO, REPL), 103.1% of slice (floor met). IWM 0, target_core negative → no rebalance. Rocket +2.17% vs IWM +0.15% today.
- ⚠️ STT still UNATTRIBUTED at broker (neither log). Not touched.

## 2026-11-04 — market_close: no trades
- Held all 8 satellites (CAKE, CDNA, CLDT, GTLB, NSIT, OABI, QMCO, REPL), 102.0% of slice (floor met). IWM 0, target_core negative → no rebalance. IWM +1.47% today.
- ⚠️ STT still UNATTRIBUTED at broker (neither log). Not touched.

## 2026-11-05 — QMCO SELL (25% trailing stop fired)
- 20 sh filled @ $15.3615 (entry $17.62; ~-12.8%), 10:36 ET. Rank was 12. Stop-out, not a thesis break.

## 2026-11-05 — PD BUY
- Shares: 21 @ ~$16.53 (prior settled close not recorded; live quote)
- Rank at pick: 23 (score 0.973) | Sector: Tech
- Catalyst / story: pure rank; filled QMCO's slot after walking ranks 9-22 (QLYS earnings 11/09, HC full, UTZ pinned, ABCL non-US). Earnings 11/24, DE-incorporated. Web search returned stale/contradictory items, no fresh red flag.
- Stop: 25% trailing (~$12.41). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Momentum rank 23, sits near the decay line, so Saturday review may swap it. Tech now NSIT/GTLB/PD.

## 2026-11-05 — midday: no trades
- All 8 satellites (CAKE, CDNA, CLDT, GTLB, NSIT, OABI, PD, REPL) hold live 25% trailing stops (verified via open orders). QMCO stop fired earlier and PD already refilled the slot, so no further refill.
- News check (GTLB, CDNA, CAKE/OABI/CLDT searched inline): results stale or undated, nothing dated today. No dilution, going-concern, guidance-cut or takeover found. No thesis break. GTLB -11.9% and CDNA -8.9% are price moves; the stop's job.
- STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-05 — market_close: no trades
- Held all 8 satellites, 103.4% of slice (floor met). IWM 0, target_core negative → no rebalance. IWM -4.44% today.
- STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-06 — midday: no trades
- All 8 satellites (CAKE, CDNA, CLDT, GTLB, NSIT, OABI, PD, REPL) hold live 25% trailing stops (verified via open orders); none fired, no slot opened, so no refill.
- News check (GTLB, CDNA, CAKE, REPL inline): GTLB nothing dated today. CDNA filed a Q3 8-K 11/5 (content not read; SEC blocks scripted fetch, search gave no guidance-cut report). REPL reported fiscal Q2 on 11/6 (details not read). No dilution, going-concern, guidance-cut or takeover confirmed. No thesis break. GTLB -15.0% and CDNA -8.8% vs entry are price moves; the stop's job.
- CDNA 11/5 earnings print and REPL FQ2 print: read the exhibits at close/next premarket. Earlier notes dated CDNA's Q3 to 10/29; that conflicts with the 11/5 8-K, so re-verify.
- STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-06 — market_close: no trades
- Held all 8 satellites (CAKE, CDNA, CLDT, GTLB, NSIT, OABI, PD, REPL), 104.3% of slice (floor met). IWM 0, target_core negative → no rebalance. IWM +0.97% today.
- CDNA 11/5 8-K and REPL FQ2 print still unread: check next premarket.
- STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-09 — PD SELL + CLDT SELL (rank decay, W45 review)
- PD 21 @ ~$15.79 (entry $16.56); CLDT 25 @ ~$16.06 (entry $14.30). Market orders ~9:45 ET, stops cancelled first. Rank decay 26 / 58 > 25.

## 2026-11-09 — AMPL BUY
- Shares: 20 @ $17.15 (Fri settled close $16.70; +2.7%)
- Rank at pick: 8 | Sector: Tech
- Catalyst / story: Q3 rev +25%, ARR +24%, FY guide raised 1.9%; DE; no S-1/S-3/424B
- Stop: 25% trailing (~$12.86). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Top-10 momentum (6-1 +139%) with a real guide raise. Replaces PD.

## 2026-11-09 — PBF BUY
- Shares: 5 @ $70.54 (Fri settled close $67.27; +4.9%)
- Rank at pick: 18 | Sector: Energy
- Catalyst / story: Q3 EPS $12.54, dividend +18%, net debt cut >$1.2B; DE; no S-1/S-3/424B
- Stop: 25% trailing (~$52.90). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Realized cracks plus deleveraging, not a crude-price bet. Replaces CLDT. NOTE: first stop was mis-set at 5%, cancelled within a minute and replaced at 25%; no fill occurred.
- Funded from sale proceeds; no IWM funding sale. VIX 23.2 (<25) so full size.

## 2026-11-09 — midday: no trades
- All 8 satellites (AMPL, CAKE, CDNA, GTLB, NSIT, OABI, PBF, REPL) hold live 25% trailing stops (verified via open orders); none fired, no slot opened, so no refill. PBF's earlier 5% stop is gone (only the 25% one is open).
- News check (GTLB, REPL, CAKE inline): results stale/undated, nothing dated today. No dilution, going-concern, guidance-cut or takeover found. No thesis break. GTLB -16.5% vs entry is a price move; the stop's job.
- STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-09 — market_close: no trades
- Held all 8 satellites (AMPL, CAKE, CDNA, GTLB, NSIT, OABI, PBF, REPL), 103.0% of slice (floor met). IWM 0, target_core negative → no rebalance. IWM +3.26% today.
- CDNA 11/5 8-K and REPL FQ2 print still unread. STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-10 — market_close: no trades
- Held all 8 satellites (AMPL, CAKE, CDNA, GTLB, NSIT, OABI, PBF, REPL), 103.6% of slice (floor met). IWM 0, target_core negative → no rebalance. IWM -0.62% today.
- CDNA 11/5 8-K and REPL FQ2 print still unread. STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-11 — midday: no trades
- All 8 satellites (AMPL, CAKE, CDNA, GTLB, NSIT, OABI, PBF, REPL) hold live 25% trailing stops (verified via open orders); none fired, no slot opened, so no refill.
- News check (GTLB, CAKE, REPL inline): results stale/undated (snippet prices did not match the broker), nothing dated today. No dilution, going-concern, guidance-cut or takeover found. No thesis break. GTLB -16.0% vs entry is a price move; the stop's job. REPL +105% vs entry, no sell on price.
- CDNA 11/5 8-K and REPL FQ2 print still unread (rule 57: needs the EDGAR row). STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-11 — market_close: no trades
- Held all 8 satellites (AMPL, CAKE, CDNA, GTLB, NSIT, OABI, PBF, REPL), 103.0% of slice (floor met). IWM 0, target_core negative → no rebalance. IWM +0.89% today.
- CDNA 11/5 8-K and REPL FQ2 print still unread. STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-12 — midday: no trades
- All 8 satellites (AMPL, CAKE, CDNA, GTLB, NSIT, OABI, PBF, REPL) hold live trailing stops (verified via open orders); none fired, no slot opened, so no refill. Own book -0.19% today vs IWM -0.77%.
- News check (GTLB, REPL inline): results stale/undated, nothing dated today. No dilution, going-concern, guidance-cut or takeover found. No thesis break. GTLB -15.5% vs entry is a price move; the stop's job. A CDNA/CAKE search matched the wrong company (Castle Biosciences, CSTL), so no usable read on those two.
- REPL (+94% vs entry) reports earnings 11/13 BMO per search (unverified); holding under the 25% stop, no sell on price.
- CDNA 11/5 8-K and REPL FQ2 print still unread. STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-12 — market_close: no trades
- Held all 8 satellites (AMPL, CAKE, CDNA, GTLB, NSIT, OABI, PBF, REPL), 103.3% of slice (floor met). IWM 0, target_core negative → no rebalance. IWM -1.68% today.
- REPL earnings 11/13 BMO unverified; CDNA 11/5 8-K and REPL FQ2 print still unread. STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-13 — midday: no trades
- All 8 satellites (AMPL, CAKE, CDNA, GTLB, NSIT, OABI, PBF, REPL) hold live trailing stops (verified via open orders); none fired, no slot opened, so no refill. Own book -0.78% today vs IWM -0.71%.
- News check (REPL, GTLB inline): results stale/undated (REPL snippet price $12.86 vs broker $21.91; GTLB snippet from Oct). Nothing dated today. No dilution, going-concern, guidance-cut or takeover found. No thesis break. GTLB -16.8% vs entry is a price move; the stop's job. REPL +99% vs entry, no sell on price.
- REPL earnings 11/13 BMO still unverified; CDNA 11/5 8-K and REPL FQ2 print still unread. STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-13 — market_close: no trades
- Held all 8 satellites (AMPL, CAKE, CDNA, GTLB, NSIT, OABI, PBF, REPL), 102.9% of slice (floor met). IWM 0, target_core negative → no rebalance. IWM -0.36% today; own book -0.34%.
- REPL earnings 11/13 BMO unverified; CDNA 11/5 8-K and REPL FQ2 print still unread. STT still UNATTRIBUTED at broker. Not touched.

## 2026-11-14 — weekly_review (W46): no trades — CLOSED claims, do NOT copy forward
- ✅ CLOSED (EDGAR, 11/07 and re-checked 11/14): "CDNA 11/5 8-K" was a Form 144 (CDNA's Q3 8-K 2.02 is 10/29). "REPL FQ2 print 11/6" was a 10-Q/A adding 10b5-1 plans; REPL reported 10/28. Nothing is unread.
- ✅ CLOSED: "REPL earnings 11/13 BMO" is false. REPL had no 11/13 filing on EDGAR (only 13G/13G-A on 11/09–11/10).
- Rule 39: do not carry either line into any future entry. Monday 11/16 market_open: 4 rank-decay swaps. See research_log "Mon 11/16".
- STT still UNATTRIBUTED (Bull's). Not touched.

## 2026-11-16 — NSIT + PBF + OABI + REPL SELL (rank decay, W46 review)
- Sold NSIT 2, PBF 5, OABI 70, REPL 32 at market after cancelling trailing stops. REPL ~+96% vs entry $10.99. Proceeds ≈ $1,681 cover the four buys, so no IWM funding sale.

## 2026-11-16 — TXG BUY
- Shares: 6 @ $55.86 | Rank 1 | Sector: Healthcare
- Stop: 25% trailing (~$41.90). Exits on stop, thesis break, or weekly rank > 25
- Thesis: Top momentum rank, Q3 filed, no dilution. Prior stop-out 11/02 at $65.91.

## 2026-11-16 — IOVA BUY
- Shares: 44 @ $7.70 | Rank 3 | Sector: Healthcare
- Stop: 25% trailing (~$5.78). Exits on stop, thesis break, or weekly rank > 25
- Thesis: ATM fully used and terminated 9/30, no fresh dilution, no binary event within 10 days. Break: new ATM/S-3 or failed readout.

## 2026-11-16 — PAYS BUY
- Shares: 37 @ $9.38 | Rank 9 | Sector: Tech
- Stop: 25% trailing (~$7.04). Exits on stop, thesis break, or weekly rank > 25
- Thesis: Q3 raised gross margin/EPS/EBITDA guides, revenue guide reaffirmed. Break: revenue-guide cut or more center losses.

## 2026-11-16 — CBRL BUY
- Shares: 5 @ $67.16 | Rank 15 | Sector: Consumer Cyclical
- Stop: 25% trailing (~$50.37). Exits on stop, thesis break, or weekly rank > 25
- Thesis: Rank 15, earnings 12/09, no contested 2026 proxy fight on EDGAR. Break: guide cut, issuance, contested-control event.

## 2026-11-16 — market_close: no further trades
- Held all 8 satellites (AMPL, CAKE, CBRL, CDNA, GTLB, IOVA, PAYS, TXG), 91.0% of slice (floor met). IWM 0, target_core negative (~-$30) → no rebalance. Own book -2.35% vs IWM -1.75%.
- NSIT/OABI/PBF/REPL exits already logged at market_open (rank decay). STT still UNATTRIBUTED (Bull's). Not touched.

## 2026-11-16 — NSIT SELL (rank decay; bookkeeping split of the combined 11/16 entry)
## 2026-11-16 — PBF SELL (rank decay; bookkeeping split of the combined 11/16 entry)
## 2026-11-16 — OABI SELL (rank decay; bookkeeping split of the combined 11/16 entry)
- Added 11/17 premarket: the combined "NSIT + PBF + OABI + REPL SELL" header was parsed as one ticker, so the reconciler flagged NSIT/PBF/OABI MISSING. No new trades, just one header per exit. Future multi-name exits get one header each.

## 2026-11-17 — midday: no trades
- All 8 satellites (AMPL, CAKE, CBRL, CDNA, GTLB, IOVA, PAYS, TXG) hold live trailing stops (verified via open orders); none fired, no slot opened, so no refill. Own book -0.84% today vs IWM -0.87%.
- News check (GTLB, CDNA, IOVA inline): GTLB results were a stale prior-year Q3 print (Dec 2025 CFO/guide), nothing dated today. CDNA: 11/05 inducement RSU grants only (not an offering). IOVA: results were old offerings (2018–2024), nothing fresh. No dilution, going-concern, guidance-cut or takeover found. No thesis break. GTLB -21.4% and CDNA -15.1% vs entry are price moves; the stop's job.
- CAKE, CBRL, PAYS, TXG, AMPL not searched (snapshot shows no unusual move). STT still UNATTRIBUTED (Bull's). Not touched.

## 2026-11-17 — market_close: no trades
- Held all 8 satellites (AMPL, CAKE, CBRL, CDNA, GTLB, IOVA, PAYS, TXG), 91.8% of slice (floor met). IWM 0, target_core negative → no rebalance. Own book +0.07% vs IWM -1.50%.
- GTLB -21.4% vs entry, nearing 25% stop (stop's job). STT still UNATTRIBUTED (Bull's). Not touched.

## 2026-11-18 — midday: no trades
- All 8 satellites (AMPL, CAKE, CBRL, CDNA, GTLB, IOVA, PAYS, TXG) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, so no refill. Own book +1.53% today vs IWM +0.62%.
- News check (GTLB, CDNA, IOVA inline): only stale or undated results, no dilution, going-concern, guidance-cut or takeover found. No thesis break.
- GTLB −21.6% vs entry at $44.49; stop trigger ≈ $43.51 (HWM $58.01), about 2% away. The stop's job; not touched. STT still UNATTRIBUTED (Bull's).

## 2026-11-18 — market_close: no trades
- Held all 8 satellites (AMPL, CAKE, CBRL, CDNA, GTLB, IOVA, PAYS, TXG), 94.0% of slice (floor met). IWM 0, target_core negative → no rebalance. Own book +1.98% vs IWM +0.39%.
- GTLB -21.7% vs entry, ~2% from its 25% stop (stop's job). STT still UNATTRIBUTED (Bull's). Not touched.

## 2026-11-19 — midday: no trades
- All 8 satellites (AMPL, CAKE, CBRL, CDNA, GTLB, IOVA, PAYS, TXG) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, so no refill. Own book +0.35% today vs IWM -1.38%.
- News check (GTLB, CDNA, IOVA inline): only stale or undated results (GTLB Q2/Q3 prints, CDNA FY25 results, IOVA 2025 data). No dilution, going-concern, guidance-cut or takeover found. No thesis break.
- GTLB -20.7% vs entry at $45.01; stop trigger $43.51, about 3% away. The stop's job; not touched. STT still UNATTRIBUTED (Bull's).

## 2026-11-19 — market_close: no trades
- Held all 8 satellites (AMPL, CAKE, CBRL, CDNA, GTLB, IOVA, PAYS, TXG), 92.6% of slice (floor met). IWM 0, target_core negative → no rebalance. Own book -2.26% vs IWM -2.19%.
- GTLB -23.0% vs entry, ~0.4% above its $43.51 stop trigger on last print (stop's job; not touched). STT still UNATTRIBUTED (Bull's).

## 2026-11-20 — GTLB SELL (25% trailing stop fired)
- 6 @ $43.365 filled 09:33 ET. Entry ~$56.74 → about -$80 (-23.6%). Stop did its job; rank was 18 at exit.

## 2026-11-20 — APPN BUY
- Shares: 6 @ $51.73 | Rank 9 | Sector: Technology
- Stop: 25% trailing (hwm $51.64 at placement). Funded from pooled cash (no IWM held, no funding sale needed).
- Thesis: Q3 beat with FY guide raised, Delaware, no offering/ATM found, earnings passed (11/05). Break: dilution, guide cut, going-concern.

## 2026-11-20 — midday notes
- Premarket rank file for 11/20 was missing; ran rank_screen.py at midday to fill the slot. Top-8 vetoes logged: SLN (non-US), RCEL/ATRC (healthcare cap), UTZ (merger). STT still UNATTRIBUTED (Bull's).

## 2026-11-20 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, IOVA, PAYS, TXG), 92.6% of slice (floor met). IWM 0, target_core negative → no rebalance. Own book -3.34% vs IWM -2.77% (lagged on the day). STT still UNATTRIBUTED (Bull's). Not touched.

## 2026-11-21 — weekly_review (W47): no trades
- Rank decay (11/20 data): PAYS 29 > 25 → Mon 11/23 REPLACE PAYS → INTA (rank 10). **VIX closed 35.89: if > 30 at the open, sell PAYS into IWM, no INTA buy.** 25–30 → INTA 3 sh, < 25 → 7 sh. See research_log W48.
- ✅ CLOSED: APPN incorporation = Delaware (10-Q cover, verified 11/21). W47 entries used 5/5 (the 11/20 midday's "1/5" was wrong). The cap resets Monday.
- STT still UNATTRIBUTED (Bull's). Not touched.

## 2026-11-23 — PAYS SELL
- 37 @ $10.10 (entry $9.38, about +$27, +7.7%). Rank decay 29 > 25 at W47 review; trailing stop cancelled first.

## 2026-11-23 — INTA BUY
- Shares: 3 @ $43.65 (half size, VIX 26.76 in the 25–30 band) | Rank 10 | Sector: Technology
- Catalyst / story: Q1 FY27 results 10/27; DE incorporation (EDGAR); no S-1/S-3/424B; no fresh news this morning. Prior settled close $43.45.
- Stop: 25% trailing (hwm $43.42 at placement, stop ~$32.57). No targets; exits on stop, thesis break, or weekly rank > 25.
- Thesis: Systematic momentum rank 10 replacing decayed PAYS; Tech now AMPL/APPN/INTA (3, at cap). Funded from pooled cash, no IWM funding sale needed. Break: guide cut, dilution, exec exit.

## 2026-11-23 — midday: no trades
- All 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, so no refill. Own book +3.10% today vs IWM +3.27%.
- News check (IOVA, CDNA, CAKE, AMPL inline): nothing fresh. IOVA Q3 record revenue 11/5; no dilution, going-concern, guidance-cut or takeover found. No thesis break. IOVA -14.4% and CDNA -12.7% vs entry are the stop's job. STT still UNATTRIBUTED (Bull's).

## 2026-11-23 — IWM BUY (CORE REBALANCE)
- 0.33 sh @ ~$265.69 (~$88). Satellites 86.9% of slice, target_core $88 > 3% band ($85). No stop on IWM. Floor met.

## 2026-11-23 — market_close
- Held all 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG), floor met. Own book +4.63% vs IWM +3.57%. STT/Bull positions not touched.

## 2026-11-24 — midday: no trades
- All 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, no refill. Own book +1.17% today vs IWM +0.56%.
- News check (CDNA, CAKE, IOVA inline): nothing fresh; no dilution, going-concern, guide cut or takeover found. CDNA -12.3% and CAKE -6.2% vs entry are the stop's job. STT/Bull positions not touched.

## 2026-11-24 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG), 86.8% of slice (floor met). IWM $88 = target (~3.1%), within band → no rebalance. Own book +1.16% vs IWM +0.63%. STT/Bull positions not touched.

## 2026-11-25 — midday: no trades
- All 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, so no refill. Own book -1.50% today vs IWM -0.33%.
- News check (IOVA, CDNA, CAKE inline): nothing fresh. IOVA's latest is the Q3 print on 11/5; CDNA and CAKE results are stale or undated. No dilution, going-concern, guidance-cut or takeover found. No thesis break. IOVA -11.1% and CDNA -12.8% vs entry are the stop's job. STT/Bull positions not touched.

## 2026-11-25 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG), 86.2% of slice (floor met). IWM $89 = target (~3.1%), within band → no rebalance. Own book -0.54% vs IWM +0.76% (lagged on the day). STT/Bull positions not touched.

## 2026-11-26 — midday: no trades (market closed, Thanksgiving)
- Alpaca clock: closed. All 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG) still hold live 25% trailing stops (verified via open orders); none fired, no slot opened, no refill. Prices unchanged from the 11/25 close. News check skipped (no session). STT/Bull positions not touched.

## 2026-11-26 — market_close: no trades (market closed, Thanksgiving)
- Held all 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG), 86.3% of slice (floor met). IWM $89 (~3.1%), no rebalance (market closed). Prices unchanged from 11/25 close. STT/Bull positions not touched.

## 2026-11-27 — midday: no trades (half-day session)
- All 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, no refill. Own book +1.11% today vs IWM +1.51%.
- News check (CDNA, IOVA, CAKE inline): nothing fresh; no dilution, going-concern, guide cut or takeover found. No thesis break. CDNA -10.5% and IOVA -7.6% vs entry are the stop's job. STT/Bull positions not touched.

## 2026-11-27 — market_close: no trades (half-day, market already closed)
- Held all 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG), 86.2% of slice (floor met). IWM ~3.1% = target, within band → no rebalance. Own book +1.02% vs IWM +2.12% (lagged on the day). All 8 stops live. STT/Bull positions not touched.

## 2026-11-28 — weekly_review (W48): no trades
- Rank decay (11/27 data): CAKE 38 and INTA 77 > 25 → Mon 11/30 REPLACE CAKE → ELF (#14, 3 sh) and INTA → VIA (#10, 7 sh). VIX closed 23.81 → full size; re-read live at the open. See research_log W49.
- ✅ CLOSED: ELF 8-K 5.02 (11/16) = CAO named principal accounting officer, CFO stays (benign). NIQ = Irish plc → hard VETO. The "ELF −21% guide disappoints" search hit is the Nov 2025 print.

## 2026-11-30 — CAKE SELL
- 3 sh @ ~$110.6 (entry $117.25, ≈ -5.7%). Rank decay 38 > 25 (W48 review). Stop cancelled first. Proceeds fund ELF.

## 2026-11-30 — INTA SELL
- 3 sh @ ~$45.4 (entry $43.65, ≈ +4.1%). Rank decay 77 > 25 (W48 review). Stop cancelled first. Proceeds fund VIA.

## 2026-11-30 — VIA BUY
- Shares: 7 @ $48.44 (Fri close $48.14, +0.6%, no gap)
- Rank at pick: 10 | Sector: Tech
- Catalyst / story: Q3 beat 11/09, Q4 platform-rev guide +26–28%; DE; no S-1/S-3/424B since 10-Q.
- Stop: 25% trailing (~$36.3). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Rank 10 momentum with a clean filing record. Break: guide cut, dilution, secondary.
- VIX 23.60 live (<25, full size). Sized via `size` (7 sh, 11.4%); funded by CAKE/INTA proceeds, no IWM sale needed.

## 2026-11-30 — ELF BUY
- Shares: 3 @ $111.06 (Fri close $112.98, -1.7%, no gap)
- Rank at pick: 14 | Sector: Consumer Defensive
- Catalyst / story: FQ2 FY27 beat and raised FY outlook (11/04); DE; no S-1/S-3/424B. Earnings 2027-02-03.
- Stop: 25% trailing (~$83.3). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Rank 14 momentum (+106% over 6 months) with a fresh raise. Break: guide cut, dilution, tariff margin reset.

## 2026-11-30 — IWM SELL (CORE REBALANCE)
- 0.33 sh @ ~$274 (~$90), entry $265.70 (+3.2%). Satellites 93% of slice, target_core ≤ 0, IWM over by 3.1% of slice (> 3% band). No stop on IWM. Floor met. A duplicate sell was rejected (422, no position) — no double order.

## 2026-11-30 — market_close
- Held all 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), 93% of slice (floor met), all 25% stops live. Own book +0.04% vs IWM +0.09%. Bull positions not touched.

## 2026-12-01 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), 94.7% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book +1.66% vs IWM +0.58%. Bull positions not touched.

## 2026-12-02 — midday: no trades
- All 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, no refill. Own book +2.55% today vs IWM +0.48%. Bull/STT positions (15% stops) not touched.
- News check (IOVA, VIA, CDNA, ELF inline): results stale/undated (old IOVA offerings 2023-24; VIA/ELF quote pages show prices inconsistent with Alpaca, so ignored). No fresh dilution, going-concern, guide cut or takeover found. VIA class-action notices are old IPO-era ads (rule 62), not a thesis break. IOVA -5.6% and VIA -1.5% vs entry are the stop's job. AMPL/APPN/CBRL/TXG not searched (all green, no flags).

## 2026-12-02 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), 95.9% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book +3.11% vs IWM +0.53%. Bull positions not touched.

## 2026-12-03 — midday: no trades
- All 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, no refill. Own book +0.10% today vs IWM -0.07%. Bull/STT positions (15% stops) not touched.
- News check (IOVA, VIA, CDNA inline): nothing fresh. IOVA's latest is the Q3 print (11/5); CDNA's is the Q3 beat and guide raise plus conference appearances; VIA hits are IPO-era or ViaSat (wrong company). No dilution, going-concern, guide cut or takeover found. No thesis break. IOVA -5.8% vs entry is the stop's job. AMPL/APPN/CBRL/ELF/TXG not searched (all green).

## 2026-12-03 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), 94.0% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book -1.57% vs IWM -0.17%. Bull positions not touched.

## 2026-12-04 — midday: no trades
- All 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, no refill. Own book +0.51% today vs IWM +0.26%. Bull/STT positions (15% stops) not touched.
- News check (IOVA, VIA, CDNA inline): nothing fresh. IOVA latest is ESMO sarcoma data (Oct); VIA latest is the Q3 print (next earnings 2027-02-26); CDNA latest is the Q3 beat and guide raise. No dilution, going-concern, guide cut or takeover found. No thesis break. IOVA -6.1% and VIA -4.1% vs entry are the stop's job. Others not searched (all green).

## 2026-12-04 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), 93.8% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book -0.18% vs IWM -0.16%. Bull positions not touched.

## 2026-12-05 — weekly_review (W49): no trades
- ✅ CORRECTED (rule 39, Alpaca `filled_avg_price`): **INTA SELL 11/30 filled 3 @ $45.00** (+$4.05, +3.1%), not "~$45.4, +4.1%". **CAKE SELL 11/30 filled 3 @ $110.49** (−$20.28, −5.8%). IWM SELL 0.33 @ $274.102.
- Rank decay (12/04 data): APPN 42, TXG 45, IOVA 162 > 25 → Mon 12/07 REPLACE IOVA → RCEL (#2, 22 sh), TXG → ATRC (#4, 5 sh), APPN → OPRT (#8, 31 sh). XNCR #3 VETO (XENITH-UC blinded interim ~year-end 2026). VIX closed 21.67 → full size; re-read the VIX at the open. See research_log W50.

## 2026-12-07 — IOVA SELL
- 44 @ $7.22 (filled_avg_price), entry $7.70, −6.2%. Rank decay (162 > 25, W49 review). Stop cancelled first.

## 2026-12-07 — TXG SELL
- 6 @ $59.78 (filled_avg_price), entry $55.86, +7.0%. Rank decay (45 > 25). Stop cancelled first.

## 2026-12-07 — APPN SELL
- 6 @ $56.21 (filled_avg_price), entry $51.73, +8.7%. Rank decay (42 > 25). Stop cancelled first.

## 2026-12-07 — RCEL BUY
- Shares: 21 @ $16.54 (Fri close $16.16, +2.4%, no gap >8%)
- Rank at pick: 2 | Sector: Healthcare
- Catalyst / story: Q3 rev +53%, FY26 guide raised to $92–94M; CMS physician payment codes final. DE, no S-1/S-3/424B. Earnings 2027-02-11.
- Stop: 25% trailing. No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Rank 2 momentum with beat-and-raise. Break: guide cut, equity raise, reimbursement reversal. VIX 22.49 → full size.

## 2026-12-07 — ATRC BUY
- Shares: 5 @ $63.68 (Fri close $66.02, −3.5%)
- Rank at pick: 4 | Sector: Healthcare
- Catalyst / story: Q3 rev +15%, GM 77.3%, net income $4.1M, FY26 guide $606–610M. DE, no offering. Earnings 2027-02-16.
- Stop: 25% trailing. No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Rank 4 momentum with profitable growth. Break: guide cut, dilution.

## 2026-12-07 — OPRT BUY
- Shares: 31 @ $11.48 (Fri close $11.39, +0.8%)
- Rank at pick: 8 | Sector: Financial
- Catalyst / story: Q3 beat, FY26 outlook raised, first y/y revenue growth since Q4 2023. DE; 11/24 ABS is loan funding. Earnings 2027-02-25.
- Stop: 25% trailing. No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Rank 8 with raised outlook. Break: guide cut, NCO spike, equity raise.

## 2026-12-07 — midday: no trades
- All 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, no refill. Own book -1.99% today vs IWM -1.12%. Bull positions (15% stops) not touched.
- News check (VIA, RCEL, OPRT inline): nothing fresh. VIA results stale/junk (Q2 date, old lawsuit ads, a price inconsistent with Alpaca, ignored). RCEL latest is the CMS payment-code item already in the thesis. OPRT latest is the 11/30 ABS (loan funding, not dilution). No dilution, going-concern, guide cut or takeover found. No thesis break. VIA -14.8% vs entry is the stop's job. Others not searched (no flags).

## 2026-12-07 — market_close: no trades
- Held all 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA), 92.4% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book -2.21% vs IWM -1.63%. VIA -14.8% vs entry is the stop's job. Bull positions not touched.

## 2026-12-08 — market_close: no trades
- Held all 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA), 93.2% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book +1.35% vs IWM -0.35%. VIA -13.3% vs entry is the stop's job. Bull positions not touched.

## 2026-12-09 — midday: no trades
- All 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA) hold live 25% trailing stops (verified via Alpaca open orders); none fired, no slot opened, no refill. Own book -1.91% today vs IWM +0.22%. Bull positions (15% stops) not touched.
- News check (VIA, ATRC, OPRT inline): nothing usable. Results were stale or junk (VIA/OPRT quoted prices don't match Alpaca, ignored per rule 33/34). No dilution, going-concern, guide cut or takeover found. No thesis break. VIA -12.3% vs entry is the stop's job. Others not searched (no flags).

## 2026-12-09 — market_close: no trades
- Held all 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA), 92.7% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book -1.38% vs IWM +0.66%. VIA -11.3% vs entry is the stop's job. Bull positions not touched.

## 2026-12-10 — midday: no trades
- All 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA) hold live 25% trailing stops (verified via snapshot open orders); none fired, no slot opened, no refill. Own book -2.61% today vs IWM -2.11%. Bull positions not touched.
- News check (VIA, ATRC, CDNA inline): nothing usable. VIA quote ($29.31) doesn't match Alpaca ($42.89), ignored; ATRC query resolved to Alphatec (ATEC); CDNA resolved to Castle Biosciences (CSTL). All wrong-company or stale (rules 33/34). No dilution, going-concern, guide cut or takeover found. No thesis break. VIA -11.5% and ATRC -8.4% vs entry are the stop's job.

## 2026-12-10 — market_close: no trades
- Held all 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA), 91.9% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book -3.00% vs IWM -3.06%. VIA -14.6% and CDNA -8.5% vs entry are the stop's job. Bull positions not touched.

## 2026-12-11 — midday: no trades
- All 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA) hold live 25% trailing stops (verified via snapshot open orders); none fired, no slot opened, no refill. Own book +1.29% today vs IWM +0.73%. Bull positions not touched.
- News check (VIA, AMPL inline): nothing usable. VIA resolved to Virgin Atlantic / old 8-K; AMPL quote ($9.83) doesn't match Alpaca ($18.37), ignored (rules 33/34). No dilution, going-concern, guide cut or takeover found. No thesis break. VIA -12.9% vs entry is the stop's job.

## 2026-12-11 — market_close: no trades
- Held all 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA), 92.8% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book -0.35% vs IWM -0.20%. VIA -15.2% vs entry is the stop's job. Bull positions not touched.

## 2026-12-12 — weekly_review (W50): no trades
- Week: 6 trades (12/07), 3 closed: IOVA −$21.12 (−0.25R), TXG +$23.52 (+0.28R), APPN +$26.88 (+0.35R). Realized +$29.28, win rate 2/3. Book −5.40% vs IWM −4.55%.
- Rank decay (12/11 data): ELF 27, CBRL 186 > 25 → Mon 12/14 REPLACE CBRL → APPN (#13, 6 sh), ELF → MTW (#24, 14 sh). VIX closed 23.25 → full size; re-read the VIX at the open. See research_log W51.

## 2026-12-14 — CBRL SELL (rank decay)
- 5 @ ~$66.80 (entry $67.16, ≈ -0.5%). Rank 186 > 25 at W50 review. Trailing stop cancelled first.

## 2026-12-14 — ELF SELL (rank decay)
- 3 @ ~$117.20 (entry $111.06, ≈ +5.5%). Rank 27 > 25 at W50 review. Trailing stop cancelled first.

## 2026-12-14 — APPN BUY
- Shares: 6 @ $56.80
- Rank at pick: 13 | Sector: Tech
- Catalyst / story: re-entry; Q3 net ARR expansion 120%, no S-1/S-3/424B, only insider Form 4s
- Stop: 25% trailing (~$42.60). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Rank back to 13 after 12/07 rank-decay exit. Break: guide cut, equity raise.

## 2026-12-14 — MTW BUY
- Shares: 15 @ ~$23.19 fill (quote 22.90) | Sector: Industrials | Rank 24
- Catalyst / story: Q3 rev +10.9%, FY guide raised; no S-1/S-3/424B
- Stop: 25% trailing (~$17.40). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Systematic momentum pick; rank 24 is on the exit line so may churn. Break: guide cut, dilution.
- Note: first stop placed on partial fill (5/13); cancelled and replaced for full 6/15.

## 2026-12-14 — market_open: 2 replacements
- Funded from sale proceeds, no IWM sale needed. VIX 23.24 → full size.

## 2026-12-14 — midday: no trades
- All 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA) hold live 25% trailing stops (verified via snapshot open orders); none fired, no slot opened, no refill. Own book +0.49% today vs IWM -0.36%. Floor met (93.3%). Bull positions not touched.
- News check (VIA, OPRT inline): nothing usable. VIA results were stale or ambiguous; OPRT resolved to OppFi (OPFI), wrong company (rules 33/34). No dilution, going-concern, guide cut or takeover found. No thesis break. VIA -15.3% and OPRT -9.1% vs entry are the stop's job.

## 2026-12-14 — market_close: no further trades
- Held all 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA), 93.5% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book +0.71% vs IWM -0.70%. VIA -13.3% and OPRT -9.1% vs entry are the stop's job. Bull positions not touched.

## 2026-12-15 — midday: no trades
- All 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA) hold live 25% trailing stops (verified via snapshot open orders); none fired, no slot opened, no refill. Own book -0.11% today vs IWM -0.91%. Bull positions not touched.
- News check (VIA, OPRT, APPN, MTW inline): nothing usable. VIA resolved to Viasat (VSAT), wrong company; APPN/MTW results were APLD/APPF or empty (rules 33/34). OPRT: only a 11/30 $372M ABS notes deal (debt funding, not equity dilution) and CFO/exec RSU new-hire grants, no ATM, going-concern, guide cut or takeover. No thesis break. VIA -16.8% and OPRT -11.6% vs entry are the stop's job.

## 2026-12-16 — midday: no trades
- All 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA) hold live 25% trailing stops (verified in snapshot open orders); none fired, no slot opened, no refill. Own book +0.66% today vs IWM +0.29%. Bull positions not touched.
- News check (VIA, OPRT inline, 2 searches): VIA resolved to Veritone (VERI), wrong company (rules 33/34). OPRT: only the 12/10 CFO/exec RSU inducement grants and the earlier $372M ABS deal; no ATM, going-concern, guide cut or takeover. No thesis break. VIA -20.4% and OPRT -14.2% vs entry are the stop's job.

## 2026-12-16 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA), 93.2% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book +1.38% vs IWM +0.86%. VIA -20.8% and OPRT -13.2% vs entry are the stop's job. Bull positions not touched.

## 2026-12-17 — midday: no trades
- All 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA) hold live 25% trailing stops (verified in snapshot open orders); none fired, no slot opened, no refill. Own book +2.05% today vs IWM +2.05%. Satellites 94.1% (floor met). Bull positions not touched.
- News check (VIA, OPRT inline, 2 searches): VIA: 12/03 CFO transition (Fain steps down, Lavoie succeeds 3/2/27), Downtowner acquisition; no ATM, going-concern, guide cut or takeover, so not a thesis break. OPRT: only the 11/30 $372M ABS (debt) and 12/10 RSU inducement grants. VIA -19.0% and OPRT -10.8% vs entry are the stop's job.

## 2026-12-17 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA), 94.4% of slice (floor met), all 25% stops live. No IWM held, target_core ≤ 0 → no rebalance. Own book +2.71% vs IWM +2.36%. VIA -19.1% and OPRT -7.9% vs entry are the stop's job. Bull positions not touched.

## 2026-12-18 — midday: no trades
- All 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA) hold live 25% trailing stops. CDNA's stop (2eba575a, hwm 91.26, stop 68.445) was absent from the snapshot's open-orders table but live at the broker: a trailing_stop re-place returned 403 "available 0, held_for_orders 4". Check `GET /v2/orders?symbols=X` before concluding a stop is missing. None fired, no slot opened, no refill. Own book +1.70% today vs IWM +1.16%. Bull positions not touched.
- News check (VIA, OPRT inline, 2 searches): VIA returned only the Sept 2025 IPO (stale); OPRT query resolved to Open Lending/LPRO, wrong company (Oportun is OPRT; rules 33/34). Nothing usable, no thesis break. VIA -14.8% and OPRT -3.2% vs entry are the stop's job.

## 2026-12-18 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA), 94.3% of slice (floor met), all 25% stops live (CDNA's verified at broker at midday). No IWM held, target_core ≤ 0 → no rebalance. Own book +0.65% vs IWM +0.64%. VIA -13.0% and OPRT -7.1% vs entry are the stop's job. Bull positions not touched.

## 2026-12-19 — weekly_review (W51): no trades
- Week: 4 trades (12/14), 2 closed. **Fill correction (Alpaca `filled_avg_price`; the 12/14 lines above quoted "~" prices):** CBRL 5 @ **$66.63** (not ~$66.80) → −$2.65, −0.8%, −0.03R; ELF 3 @ **$117.01** (not ~$117.20) → +$17.85, +5.4%, +0.21R. APPN 6 @ $56.80 and MTW 15 @ $23.19 confirmed. Realized +$15.20, win rate 1/2. Book +3.71% vs IWM +1.35% (+2.36 pts).
- Rank decay (12/18 data): MTW 82, OPRT 35 > 25 → Mon 12/21 REPLACE MTW → EXPO (#20, 3 sh), OPRT → SBC (#32, 54 sh); alternate ARHS #34. VIX closed 17.39 → full size. See research_log W52.

## 2026-12-21 — MTW SELL
- Shares: 15 @ $23.41 (filled_avg_price). Entry $23.19 (+0.9%). Exit: rank decay 82 > 25 at W51 review. Stop cancelled first.

## 2026-12-21 — OPRT SELL
- Shares: 31 @ $10.80 (filled_avg_price). Entry $11.48 (−5.9%). Exit: rank decay 35 > 25 at W51 review. Stop cancelled first.

## 2026-12-21 — EXPO BUY
- Shares: 3 @ $94.78 (filled_avg_price; prior settled close $94.04, +0.8%)
- Rank at pick: 20 | Sector: Industrials
- Catalyst / story: Q3 rev +18.1% vs $155.5M consensus, FY26 guide + EBITDA margin raised
- Stop: 25% trailing (~$71.09). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Engineering/scientific consulting beat-and-raise, DE-incorporated, no S-1/S-3. VIX 17.3, full size.

## 2026-12-21 — SBC BUY
- Shares: 53 @ $6.55 (filled_avg_price; prior settled close $6.46, +1.4%; corrected 12/22, $6.39 was the 12/17 close)
- Rank at pick: 32 (REPLACE OPRT) | Sector: Industrials (per ranker)
- Catalyst / story: rank-driven; 12/17 8-K is director appointments; $20M buyback; S-3 shelf with no takedown
- Stop: 25% trailing (~$4.91). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: Momentum rank 32 replacement; watch float 18% and ADV ~300k. Break: takedown, guide cut, holder sale.

## 2026-12-21 — midday: no trades
- All 8 satellites (AMPL, APPN, ATRC, CDNA, EXPO, RCEL, SBC, VIA) hold live 25% trailing stops (verified via `GET /v2/orders?status=open`); none fired, no slot opened, no refill. Own book -0.16% today vs IWM +0.01%. Bull positions not touched.
- News check (SBC, EXPO inline, 2 searches): SBC (SBC Medical): shelf S-3 effective 12/30/25 with $20M buyback, 12/2026 director appointments and investor conferences; no takedown found, no thesis break. EXPO: nothing new (CEO small sale, UBS PT cut to $75 neutral); no dilution, guide cut or takeover. VIA -14.1% vs entry is the stop's job.

## 2026-12-21 — market_close: no further trades
- Held all 8 satellites (AMPL, APPN, ATRC, CDNA, EXPO, RCEL, SBC, VIA), 92.8% of slice (floor met), all 25% trailing stops verified open at the broker. No IWM held, target_core ≤ 0 → no rebalance; cash 7.2% (within buffer). Own book +0.50% vs IWM +0.29%. Since 7/20 +2.74% vs IWM -8.46% (+11.19 pts; picks +11.63, t +1.24). Realized today -$17.78 (MTW +$3.30, OPRT -$21.08). VIA -13% vs entry is the stop's job. Bull positions not touched.

## 2026-12-22 — midday: no trades
- All 8 satellites (AMPL, APPN, ATRC, CDNA, EXPO, RCEL, SBC, VIA) hold live 25% trailing stops (verified via `GET /v2/orders?status=open`); no orders closed today, no slot opened, no refill. Own book -0.30% today vs IWM -0.95% (12:15 ET). Bull positions not touched.
- News check (8 searches, one per holding): no offering, ATM, going-concern, failed trial, guide cut or takeover surfaced. Seen: CDNA inducement RSUs and ASH data; RCEL board change; SBC $50M S-3 shelf, no new takedown found; VIA CFO transition. VIA -13.6% vs entry is the stop's job.

## 2026-12-22 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, ATRC, CDNA, EXPO, RCEL, SBC, VIA), 92.1% of slice (floor met), all 25% stops open. No IWM held, no rebalance. Own book -0.61% vs IWM -0.69%. Bull positions not touched.

## 2026-12-23 — midday: no trades
- All 8 satellites (AMPL, APPN, ATRC, CDNA, EXPO, RCEL, SBC, VIA) hold live 25% trailing stops; none fired, no slot opened, no refill. 8 news searches, no thesis break. Own book today -1.52% vs IWM -0.87%. Bull positions not touched.

## 2026-12-23 — market_close: no trades
- Held all 8 satellites (AMPL, APPN, ATRC, CDNA, EXPO, RCEL, SBC, VIA), 91.3% of slice (floor met), all 25% stops open. No IWM held, no rebalance. Own book -1.49% vs IWM -0.29%. Bull positions not touched.

## 2026-12-24 — midday: no trades
- All 8 satellites (AMPL, APPN, ATRC, CDNA, EXPO, RCEL, SBC, VIA) hold live 25% trailing stops; none fired, no slot opened, no refill. 8 news searches, no thesis break found. Own book today +0.61% vs IWM +0.64%. Bull positions not touched.

## 2026-12-26 — weekly_review (W52): no trades
- Week: 4 trades (all 12/21), 2 closed. All fills match Alpaca `filled_avg_price`: MTW 15 @ $23.41 → +$3.30, +0.9%, +0.04R; OPRT 31 @ $10.80 → −$21.08, −5.9%, −0.24R; EXPO 3 @ $94.78; SBC 53 @ $6.55. Realized −$17.78, win rate 1/2. Book −0.69% vs IWM +0.47% (−1.16 pts; picks −1.22).
- **Correction:** the 12/23 market_close line (−1.49% vs IWM −0.29%) spanned two sessions because the 12/22 bar was missing. Settled 12/23 figures: book −0.87% vs IWM +0.45%.
- Rank decay (12/24 data): SBC ineligible (ADV < 300k) → Mon 12/28 REPLACE SBC → ANF (#42, 1 sh). VIX closed 14.82 → full size. See research_log W53.

## 2026-12-28 — SBC SELL
- Shares: 53 @ $5.95 (filled_avg_price; entry $6.55; prior settled close $6.33, -6.0%)
- P&L: -$31.80 (-9.2%)
- Reason: ineligible on the ranker (ADV < 300k) at the W52 review. Trailing stop cancelled first.

## 2026-12-28 — ANF BUY
- Shares: 1 @ $193.58 (filled_avg_price; prior settled close $186.39, +3.9%)
- Rank at pick: 42 (score 0.935) | Sector: Consumer Cyclical
- Catalyst / story: Q3 record sales and FY26 guide raise (11/24); no new red flag this morning
- Stop: 25% trailing (~$145.28). No targets; exits on stop, thesis break, or weekly rank > 25
- Thesis: 6-1 momentum replacement for SBC with HC and Tech full. Break: holiday/FY guide cut (ICR week ~1/11), equity raise.

## 2026-12-28 — midday: no trades
- All 8 satellites (AMPL, ANF, APPN, ATRC, CDNA, EXPO, RCEL, VIA) hold live 25% trailing stops (verified via `GET /v2/orders?status=open`); none fired. SBC → ANF already filled at the open, so no slot is open. 8 news searches, no thesis break found (search results only, EDGAR not checked). Own book today -0.34% vs IWM -0.33% (12:15 ET). Bull positions not touched.

## 2026-12-28 — IWM BUY — CORE REBALANCE (market_close)
- 0.4368 sh @ $267.178 (filled_avg_price, 15:58 ET, order bef74c3f). About $116.70; core, no stop, not counted in weekly entries.
- Slice $2,934; satellites ~$2,523 (86%, floor met); target core = slice - satellites - 10%. All 8 held overnight, stops live.


## 2026-12-29 — NO TRADE (market_close) — 8 held overnight, no fills, no rebalance
- No orders filled today (`/v2/orders?status=closed` empty); all 8 25% trailing stops live. No satellite closed: price alone is the stop's job.
- Slice $2,959; satellites $2,550 (86.2%, floor met); IWM $116 vs target ~$114 (inside 3% band, no trade); cash 9.9%.
- Own book +0.99% vs IWM -0.19% (agent_performance). Since 7/20 +1.30% vs IWM -8.76% (+10.06 pts; picks +10.47, t +1.11).

## 2026-12-30 — midday: no trades
- All 8 satellites (AMPL, ANF, APPN, ATRC, CDNA, EXPO, RCEL, VIA) hold live 25% trailing stops (verified via open orders); none fired, no slot opened, no refill. 8 news searches, no thesis break found. Own book today -0.27% vs IWM -1.53% (12:15 ET). Bull positions not touched.

## 2026-12-30 — NO TRADE (market_close) — 8 held overnight, no fills, no rebalance
- No orders filled today; all 8 25% trailing stops live.
- Satellites 86.4% (floor met); IWM in band; cash 9.7%.
- Own book -0.15% vs IWM -1.57% (live, 15:59 ET).

## 2026-12-31 — NO TRADE (market_close) — 8 held over the holiday, no fills, no rebalance
- No orders filled today (closed-orders query empty); all 8 25% trailing stops open.
- Slice $2,931; satellites 86.5% (floor met); IWM 3.9% (inside 3% band); cash 9.7%.
- Own book -0.51% vs IWM -0.87% (live, ~15:59 ET). Since 7/20 +0.62% vs IWM -11.00% (+11.62 pts; picks +11.98, t +1.27: not evidence).

## 2027-01-01 — NO TRADE (market closed, New Year's Day) — 8 held, no fills, no rebalance
