# Rocket Lessons Learned

Read every session. Full text for every rule number (incl. those retired at W44): `memory/archive/lessons_history.md`.
**New lessons must replace a check or state what they let through.** Tool defects go under Instruments.
> 🔁 **2026-10-17 — REBUILT AS RANK → JUDGE (Ben: "rebuild rocket tonight").** Read CLAUDE.md
> "How Rocket Picks Stocks" before anything else. Selection = `scripts/rank_screen.py` (6-1 month
> momentum ÷ vol, ~1,800 small caps $150M–$10B) → your judgment → up to 8 satellites at ~12%, 25%
> trailing stop, no profit ladders, exits on stop / thesis break / weekly rank > 25. Every BUY, top-8
> VETO and non-stop EXIT is logged with `scripts/candidate_ledger.py` and scored vs IWM.
> Why: 22 straight sessions below the 50% floor (9/17–10/16), 0% in stocks after 10/5. The checklist
> below rejected nearly everything and nothing measured what it rejected.
> - **Data-integrity rules stay BINDING** (date every bar, verify the settled close, scanner % is not data,
>   instruments section).
> - **Selection rules are ADVISORY** (1 named-dated catalyst, 2 day-2 entry, 4, 5, 13 cap math, 14 ADV,
>   stop-fit 54c, 67 midday cut, and any rule that rejects a candidate). They may inform a logged, scored
>   VETO; one regains hard-veto power only if the ledger shows its vetoes underperformed the BUYs (≥ 10 distinct names at 20d).
> - Stops: **25% trailing, never tightened**. Rules citing 7%/5%/3% stops or −5% cuts are superseded.
> - Hard vetoes that remain: non-US incorporation (52c), binary event ≤10 trading days, earnings ≤5,
>   fresh dilution / going concern / pinned takeover / reverse split / pump (judgment, logged).

## Standing Rules — Trading
5. **A beat without a raise disqualifies.** 5a: size the raise as a %; <1% is cosmetic (PD, CHPT, SWBI, AVO). 5c: check the guide against the quarter just reported. 5d: check pass-through against the company's own prior guide. 5e: a one-off bigger than net income IS the beat. 5f: a reaffirmed or reinstated guide is a 0% change. 5g: KMTS (+2.9%, 284% pass-through) shows what a real raise looks like.
8. **Dilution check runs first.** A 403 is not clean. Grade the structure (VWAP converts are a kill; an undrawn shelf with <1yr runway is a risk). 8b: an S-8 is not an offering. 8e: a "cash-rich" PR can be advertising the dilution that created the cash.
27. **A tiny range on huge volume means a pinned deal price** (tender, merger-of-equals). Check high−low first.
29. **The event calendar is a gate.** A trailing stop can't protect against a data gap. No entries into a binary readout, or on FOMC day.
31. **Mandate exclusions** (crypto treasuries, etc.): check the mandate before the chart.
33/34. **Date the news against the bars** (a search result is not a date). Flags near a threshold stand down on a trend, never on one print.
35. **A correct rule can cost money for a while.** Record the tally and don't relax it on one outcome.
38. **"Could not confirm" = FAIL.** Prove the source isn't broken (run a control) before believing a blank.
39. **Rocket's own notes are claims, not facts.** Re-verify anything copied forward.
46. **Use median ADV, never the mean.** Any catalyst, IPO or atypical window contaminates the mean. Read the last 5 sessions. A wide premarket spread only counts if the median also fails.
57. **Only the issuer's filing confirms a catalyst's CONTENT.** Check the 8-K Item: 7.01 (furnished) vs 1.01 (material agreement).
60. **A blank `stateOfIncorporation` on a recently renamed shell = FAIL.** Serial rebrands into a hot story are a second kill.
62. **Law-firm "investor alerts" are ads.** Date the underlying event.
65. **The Nasdaq calendar's eps fields can turn a miss into a beat.** Always read the 8-K exhibit for revenue, EPS basis and the guidance verb.
70. **Name the prior SETTLED close in the entry log line and quote today's % against it** (2026-09-26, RARE: logged "+2.8%, fresh high" vs the wrong close; it was −3.6%, a day-2 fade). Applied cleanly on AGEN 9/29. It makes a good day-2 entry easier to see, as well as blocking a bad one.

## Standing Rules — Satellite floor
56–69 (breach logs). **The IWM cap was lifted 2026-10-06 (Ben).** An unfilled floor sits in IWM, never in cash. The 50% floor is still a guardrail: it is measured, flagged every session and escalated under rule 8. To fund a satellite, SELL the IWM shortfall right before the BUY (log it as `CORE FUNDING`). Log one line per breach in the session notes; a breach is not a lesson. A missing session is not a confirming data point (58). (The 3 × 15% < 50% design note was retired 10/17: 8 slots at 12.5%.)

## Standing Rules — Universe gates
13. Universe is $150M–$10B since 10/17; **the cap gate is entry-only** (W44: TXG drifted over $10B while #1; growth is not an exit). 14. ADV near the gate → re-verify on the median. 52c. **Domicile = state of incorporation** (EDGAR `stateOfIncorporation`), ruled 9/17.

## Standing Rules — Instruments and tooling
15. `nan` / `0.0x` / blank = a broken instrument. 16. Verify a fix on a live artifact. 17. **The scanner is a name source only.** Its price, Change % and RelVol fields break without warning and uncorrelated (17f/17g/64). Reconcile against settled bars and `detail`. 55b/59: arithmetic that reconciles doesn't prove a trade happened. 66: `sip` returns 403 on this plan, so premarket quotes are indicative only.
18–20. `close` fully liquidates; use `sell SYMBOL QTY` for partials. Trailing stops need whole shares. Log exits the same day. 20b: join two trades in one trade_log header with **`+`**, never `/`. The reconciler splits on `+` only (KELYA showed MISSING 11/02–11/03). **Each segment needs its own verb**: `NSIT SELL + PBF SELL`, never `NSIT + PBF SELL`. On 11/16 only the last segment carried SELL, so NSIT/PBF/OABI showed MISSING (fixed 11/17 with per-name headers).
21/47. **Token budget is a trading risk.** Fewer than 5 searches → do them inline. A starved routine leaves a silent gap: grep for the expected dated entry, and fix the gap rather than just flagging it (47c).
23. **Rocket can't measure Rocket from the snapshot.** Use the hand-built book (23a), carried forward by fills.
24. **Display share counts are rounded.** Pull the raw qty from `GET /v2/positions` for any arithmetic. The snapshot's weekly trade counter is broken; count trades from `trade_log.md`. 25: if the snapshot fails on one endpoint, curl that path. 25b: the ranker's volume filter and `eligibility` use different windows (MTW was "NOT ELIGIBLE" in one and PASS in the other on 12/16–12/17). Rank decay is decided by the ranker at the weekly review.
43. **Count output rows against tickers requested** on every multi-ticker call. `eligibility`/`price` silently drop rows and still exit 0.
44. **Name the rebalance basis** (slice vs book). Escalated.
50. **Continuous futures roll**, so a naive % is a calendar spread. `macro` corrects it and prints naive vs true.
**Never `source` a `.env` file in the shell** (12/23): a malformed line in `../.env` printed credential-like values in the error text. Scripts load env themselves. Lets through: nothing.

## Rules From Real Trades — 5 most recent
- **W52 (12/21–12/24):** C+. Book **−0.69%** vs IWM +0.47% (**−1.16 pts**, picks −1.22). Satellites **91.9%**, 0/4 breaches. **Don't fill a slot with a name already sitting on its exit line.** SBC was bought at rank 32 (exit line 25) with 300.8k average volume (floor 300k). Both margins were on the card, and it was ineligible three sessions later. The swap cost ≈ 0.9 pt, most of the week's gap. Advisory, one name; the rule conflict behind it is escalation 9 in research_log. Also: **for an unexplained drop, check index additions.** Four sessions searched for an offering behind CDNA's −11%; it had just joined the S&P SmallCap 600, and the 8.9M-share day on 12/18 was the clue. Instruments: the snapshot's "TODAY" can span two sessions when a daily bar is missing (12/23 logged −1.49%; the settled figure is −0.87%). Lets through: names ranked ≤ 25 with clear volume margin, unchanged.
- **W51 (12/14–12/18):** B+. Book **+3.71%** vs IWM +1.35% (**+2.36 pts**). Satellites **93.7%**, 0/5 breaches. **A logging rule written at a review does not bind the routine that logs.** The W49 rule says fills come from `filled_avg_price`, yet market_open logged the 12/14 exits from quotes: CBRL "~$66.80" (order: **$66.63**) and ELF "~$117.20" (**$117.01**). The P&L was overstated by $1.45. The W51 review now pulls every fill from `GET /v2/orders?status=closed` and corrects the log. Also: the snapshot's open-orders table dropped CDNA's live stop at the 12/18 midday. Before treating a stop as missing, check `GET /v2/orders?symbols=X`. Lets through: nothing; it replaces quote-based fill lines.
- **W50 (12/07–12/11):** C+. Book **−5.40%** vs IWM −4.55% (**−0.85 pts**). Satellites **92.6%**, 0/5 breaches. **Name what actually moved a pick before buying it.** ATRC was bought Monday at rank 4 on a "Q3 beat" card. The real driver was a **+23.9% jump on Fri 12/04** (Edwards paused a rival device), which the review and the premarket both missed. It gave back 10% by Friday (65.98 → 59.12). The >8% gap rule compares the open to Friday's close, so it cannot see a spike that happened *on* Friday. Before a BUY, look at the last 5 settled bars: if one moved ±15% or more, find its cause and write it on the card. Advisory (selection rule), 🧪 TESTING in strategy.md. Lets through: spikes with a named cause are still bought.
- **W49 (11/30–12/04):** B+. Book **+2.99%** vs IWM +0.73% (**+2.25 pts**). Satellites **94.3%**, 0/5 breaches. CBRL's beat-and-raise carried it. **Fill prices come from the order, never a quote.** The 11/30 trade_log logged INTA "~$45.4, +4.1%" and CAKE "~$110.6". Alpaca `filled_avg_price` says $45.00 (+3.1%) and $110.49. Every exit/entry line quotes `filled_avg_price` from `GET /v2/orders`; a "~" price is a claim (rule 39). Also: a search result's date can be in the future (IOVA "Dec 18, 2026 grants @ $2.46"), and a ticker query can resolve to another company (CDNA → Cardiff Oncology). Lets through: nothing; it replaces quote-based estimates.
- Breach log: 20 consecutive breaches through 10/16 (archived). The streak ended 10/19. W43 and W44 met the floor at 10/10 closes. Append one line per new breach below.
