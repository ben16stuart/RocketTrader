# Rocket Research Log — Watchlist & Catalyst Notes

Updated by pre-market and midday sessions. Target ≤120 lines. Archive resolved or stale
entries to `memory/archive/research_log_history.md` (the W41 board was archived there 2026-10-10).

---

> 🔁 **2026-10-17 — REBUILT AS RANK → JUDGE (Ben: "rebuild rocket tonight").** Read CLAUDE.md
> "How Rocket Picks Stocks" before anything else. Selection = `scripts/rank_screen.py` (6-1 month
> momentum ÷ vol, ~1,800 small caps $150M–$10B) → your judgment → up to 8 satellites at ~12%, 25%
> trailing stop, no profit ladders, exits on stop / thesis break / weekly rank > 25. Every BUY, top-8
> VETO and non-stop EXIT is logged with `scripts/candidate_ledger.py` and scored vs IWM.
> Why: 22 straight sessions below the 50% floor (9/17–10/16), 0% in stocks after 10/5. The checklist
> below rejected nearly everything and nothing measured what it rejected.
> The Week 52 board was archived on 2026-12-26, the Week 51 board on 2026-12-19, the Week 50 board on 2026-12-12, the Week 49 board on 2026-12-05, the Week 48 board on 2026-11-28, and the Week 47 board (11/16–11/19 daily notes, TXG/IOVA/PAYS/CBRL entry cards) was archived to `archive/research_log_history.md` on 2026-11-21.


## Watchlist — Week 53 (Mon 12/28 – Thu 12/31; Fri 1/1 holiday), built at the W52 review Sat 12/26  ← CURRENT

Book (12/24 close): 8 satellites = 91.3% of a $2,936 slice. No IWM. Cash 8.7% (pooled $913). 12.5% cap ≈ **$367**. Weekly entry cap resets to **5**.
Ranking (`rank_screen.py --no-save`, **12/24 data**, 628 eligible): RCEL 1, VIA 2, APPN 3, CDNA 7, AMPL 11, ATRC 15, EXPO 21, **SBC NOT ELIGIBLE** (avg volume 298k vs the 300k floor; it ranked 68 on 12/21 data) → 1 replaced.
After the swap: HC = RCEL/CDNA/ATRC (full). Tech = VIA/APPN/AMPL (full). Industrials = EXPO. Cons Cyc = ANF.

### Mon 12/28 — REPLACE SBC → ANF (rank 42). Status: DONE 12/28 (SBC sold 53 @ $5.95, ANF 1 @ $193.58)
**🚦 VIX closed 14.82 (12/24) → full size.** Re-read at the open: 25–30 → half (ANF is 1 share, so skip it), > 30 → sell SBC anyway and carry the buy.
**Order:** cancel SBC's trailing stop (8a153e79…), `sell SBC 53`, log `candidate_ledger.py log SBC EXIT "ineligible: ADV < 300k (rank 68 on 12/21 data) at W52 review"`. Then BUY ANF 1 sh, 25% trailing stop, `log ANF BUY "..." --rank 42`. One trade_log header per name; fills from `filled_avg_price`. The SBC exit stands even if its volume ticks back over 300k.
**At the close:** satellites will be ≈ 86% and cash ≈ 14%, so the normal sweep should put the excess over the 10% buffer (≈ $110) in **IWM**. That is a fractional core buy, no stop.
1. **ANF #42 (Cons Cyc)**: Abercrombie & Fitch. **DE** (SEC filer name "/DE/"). Q3 (8-K 11/24): record sales; FY26 sales growth raised to ~6% from 5%, operating margin 14.5–15%, EPS $13.70–13.90, ≥ $500M buybacks; Q4 sales guide ~+7%. The stock rose +19.7% on 11/24 on that report. Yahoo's filing index shows no S-1/S-3/424B since 10/15 (it may omit them; EDGAR 403). Earnings 2027-03-03. Thu close **$186.39** → `size ANF 186.39 139.79` = **1 sh** (6.3%; two would break the 12.5% cap). Break: holiday/FY guide cut.
   - ⚠️ **ICR conference is Jan 11–13 (≈ 9 trading days after entry)** and ANF is expected to give a holiday update there. It is not a listed hard veto (not FDA, not earnings), and at 6.3% the size is small. Premarket: check whether a date is set.
   - ⚠️ **Rank 42 is already past the exit line (25).** Unless it climbs, the W53 review will have to sell it. See escalation 9.
- **If ANF fails a check or opens > 8% above $186.39 on no news:** leave the slot in IWM. The floor is met without it. FOSL 57, FIGS 60, HGTY 61, ASO 62 are unvetted and further down.
- **Skipped on the way down (log as VETOs Monday premarket against Monday's ranks):** XNCR 4, XERS 5, KOD 9, CERT 20, CON 22, EMBC 25 (HC cap). GDYN 6, BOX 12, EPAM 13, EXLS 16, VNT 17, BLKB 18, PCTY 19, ALRM 23 (Tech cap). RSKD 10 (Israel). ECO 14, BGIN 24 (FAIL non-US HQ). **COTY 8: judgment VETO, renewed.** Its strategic review is still due by the end of calendar 2026, so the outcome can land this week. Goldman Sell with a $2.80 target; $3.56 close, near the $3 floor. **Once the outcome is out, re-judge it: that reason expires.**
- Ranks 26–40 are HC/Tech-capped, FAIL on HQ, or NIQ 34 (Irish). **ADT 41: judgment VETO, pinned takeover** (Thrive Holdings, $10.00 cash, announced 10/29; the stock closed $10.00).
- **Binary events, held names, W53:** none found. Earnings all fall Feb 4 or later. CDNA's patent-appeal ruling has no date.

### ✅ Premarket re-check Mon 12/28 (06:20 ET): SBC → ANF CONFIRMED
- Ranker still on 12/24 data (627 eligible), same ranks as the review. SBC still ineligible (volume < 300k) → sell 53. One open slot after the sale; weekly entries 0/5.
- **ANF — Abercrombie & Fitch (rank 42, score 0.935). Status: BOUGHT 12/28, 1 @ $193.58, 25% trail.**
  - Why it ranks: 6-1 +84%, vol 65%, 57% above 200d.
  - Story: Q3 record sales and FY guide raise (11/24). No news found since then.
  - Break: holiday/FY guide cut, or an equity raise.
  - Entry: market at 9:35 | Stop: 25% trailing | Size: **1 sh** ($186.39 = 6.3%). Skip if it opens > 8% above $186.39 (> $201.30) on no news.
  - Checks: `eligibility` PASS ($7.8B, 1.25M volume, earnings 3/03). Yahoo index: no S-1/S-3/424B; latest are a 10-Q (12/04), an 8-K/A (11/24) and an S-8 (9/04, not an offering). EDGAR not checked at the source. Last 8 bars: no ±15% day.
  - ⚠️ No 2027 holiday-update date found. In 2026 it came with ICR week (Jan 12), and that cut hit the stock ~17%. Expect the same window, ~Jan 11 (9 trading days out). Not a listed hard veto; the 1-share size limits it.
- **COTY 8: VETO stands, now sourced.** Coty's 11/04 release: "completing the strategic review by the end of calendar 2026". No outcome found as of today. Re-judge when it lands.
- Holdings news (7 searches; SBC skipped, exiting): no thesis break found. APPN +4.3% on 12/22 and EXPO's new 52-week high on 12/24 are price only. CDNA presents at JPM Jan 11.
- 19 VETOs logged (ranks 4–25 plus ADT 41).

### Premarket Tue 12/29 (06:20 ET): 8/8 held, 0 open slots, no orders for 9:35
- Ranker on fresh **12/28 data** (628 eligible): RCEL 1, APPN 3, VIA 4, CDNA 8, AMPL 10, ATRC 16, EXPO 20, **ANF 26** (was 42; one place past the exit line of 25). Rank decay is weekly, so the W53 review decides.
- Holdings news (8 searches, search results only, EDGAR not checked): no thesis break found. Nothing new dated after 12/24 surfaced.
  - VIA: CFO Fain sold 48,704 sh on 12/16–12/17 at ≈ $37.98, to cover RSU tax (Form 4). The price fits the settled bars (12/16 low $37.01). Not a break.
  - RCEL: presents at JPM Jan 14; Q3 release reaffirmed cash-flow breakeven for the December quarter, so a miss there would matter.
  - ANF: still no 2027 holiday-update date. ⚠️ **Search trap:** the "tumbled 15.7%, ~5% Q4 growth" stories are from **January 2026**, not now.
- COTY 7: no strategic-review outcome found. Re-judge when it lands (due by 12/31).
- No VETOs logged: with 0 slots nothing was skipped (as on 12/22–12/25).

### Premarket Wed 12/30 (06:20 ET): 8/8 held, 0 open slots, no orders for 9:35
- Ranker on fresh **12/29 data** (602 eligible): RCEL 1, VIA 2, APPN 3, CDNA 6, AMPL 9, ATRC 12, EXPO 19, **ANF 27** (exit line 25). Rank decay is weekly, so the W53 review decides.
- Holdings news (9 searches, search results only, EDGAR not checked): no thesis break found, nothing new dated after 12/24.
  - ✅ **RCEL 424B5 (open since 12/29 midday): old, not a new offering.** Per a search summary of the filing, the supplement is dated 4/09/2026 and covers up to 650k shares under lender Perceptive's warrant (≈ 2% of shares, ≈ $2.2M if exercised). Yahoo's index shows no RCEL offering filing since the 3/31 S-3 (the 8/25 S-8 is not an offering); it also omits this 424B5, so it is not proof.
  - ANF: still no 2027 holiday-update date.
- COTY 14 (was 7): no strategic-review outcome found. Due by 12/31; re-judge when it lands.
- FIGS 20 (Cons Cyc) is the only unheld name ranked ≤ 20 outside HC/Tech that passes the gate, besides COTY. Unvetted; first look for the W53 review if ANF is sold.
- No VETOs logged: with 0 slots nothing was skipped (as on 12/29).

### Premarket Thu 12/31 (06:20 ET): 8/8 held, 0 open slots, no orders for 9:35
- Ranker on fresh **12/30 data** (569 eligible): RCEL 1, CDNA 4, VIA 5, APPN 8, AMPL 18, EXPO 20, ATRC 21, **ANF 23** (was 27, back inside the exit line of 25). All 8 are ≤ 25 today; the W53 review decides on its own data.
- Holdings news (8 searches, search results only, EDGAR not checked): no thesis break found, nothing dated after 12/28 surfaced.
  - ANF: still no 2027 holiday-update date. The "~5% Q4 growth, stock tumbles" story came up again: it is from **January 2026**.
- COTY 14: no strategic-review outcome found. The company's deadline is today; re-judge when it lands.
- FIGS 12 and FOSL 17 (both Cons Cyc, gate OK) are the unheld names outside HC/Tech ranked ≤ 25 besides COTY. Unvetted; first looks for the W53 review if a slot opens.
- No VETOs logged: with 0 slots nothing was skipped (as on 12/30).

### Premarket Fri 1/01/2027 (06:20 ET): MARKET CLOSED (New Year's Day); 8/8 held, 0 open slots, next open Mon 1/4 9:30 ET
- Ranker on fresh **12/31 data** (547 eligible): RCEL 2, CDNA 4, VIA 5, APPN 8, AMPL 12, ANF 17, EXPO 25 (on the line, not past it), **ATRC 28 (past the exit line of 25; was 21)**. No session before the W53 review, so it sees this same settled data.
- **For the W53 review (Sat 1/2):** on this data ATRC is a rank-decay sale Monday, which frees one HC slot. Unheld HC names ranked ≤ 25: XNCR 1, XERS 3, KOD 6, SGHT 20, OABI 21, EMBC 22, HAE 24. Outside HC/Tech: FIGS 11, FOSL 15, COTY 16. **None vetted today** (binary events, dilution, incorporation all still to check). Tech stays full.
- Holdings news (8 searches + 1 follow-up, search results only, filings not opened): no thesis break found.
  - ATRC: a search summary said FY26 adj. EPS guidance was "lowered to $0.00–0.04". That is an earlier 2026 cut; a later headline has it **raised on 11/03 to $0.40–0.46** from $0.24–0.32. Not a break. New to the card: SentreHEART damages litigation is pending (size not found). JPM Jan 13.
  - RCEL: new RECELL physician codes reported in effect today; JPM Jan 14. ANF: still no 2027 holiday-update date.
- COTY 16: no strategic-review outcome found, and the company's own end-2026 deadline has passed. Re-judge at the review; "outcome due by 12/31" no longer works as the veto reason.
- No VETOs logged: with 0 slots nothing was skipped.

### Held satellites — thesis cards (break = specific news, never price)
- **CDNA** (4 @ $86.10, HC): Q3 rev +39%, 3rd straight guide raise. Patent appeal heard 11/09 (≈$96M): no ruling found yet. **−11% on 12/22–12/23: likely the index-inclusion unwind** (S&P SmallCap 600 before the 12/21 open; 8.9M shares on 12/18). Break: guide cut, Medicare/LCD hit, equity raise.
- **RCEL** (21 @ $16.54, HC, bought 12/07): AVITA Medical. Q3 rev +53%, FY26 guide raised to $92–94M; CMS RECELL physician codes effective 1/1/27. Earnings 2027-02-11. Break: guide cut, equity raise, reimbursement reversal. ⚠️ **Search trap:** "RCEL" queries return Vericel (VCEL). Search "AVITA Medical".
- **ATRC** (5 @ $63.68, HC, bought 12/07): AtriCure. Q3 rev +15%, profitable, FY26 guide $606–610M. ✅ **Rank driver found (W50):** ATRC jumped +23.9% on Fri 12/04 (53.28 → 65.98) when Edwards Lifesciences paused a rival device launch. The W49 card missed this; the buy came the session after the spike. Piper conference 12/01: open ablation up mid-teens YTD. Earnings 2027-02-16. Break: guide cut, dilution.
- **AMPL** (20 @ $17.15, Tech): Q3 rev +25%, FY guide +1.9%. Break: guide cut, equity raise.
- **APPN** (6 @ $56.80, Tech, re-bought 12/14): Q3 net ARR expansion 120%. Earnings 2027-02-18. Break: guide cut, equity raise.
- **EXPO** (3 @ $94.78, Industrials, bought 12/21): Exponent. Q3 rev +18.1%, FY26 guide raised. Earnings 2027-02-04. Break: guide cut, loss of a major client line.
- **SBC (exits Mon 12/28)** (53 @ $6.55, Industrials per ranker, bought 12/21): SBC Medical. $20M buyback; S-3 shelf, no takedown found. Earnings 2027-03-25. Break: shelf takedown/offering, guide cut, controlling-holder sale.
- ~~MTW~~ (rank decay 12/21 @ $23.41, +0.9%; $24.38 by 12/24, so the exit cost ≈ 4%).
- ~~OPRT~~ (rank decay 12/21 @ $10.80, −5.9%; $10.81 by 12/24, flat).
- ~~IOVA~~ (12/07 @ $7.22, −6.2%; $6.50 by 12/11, so the exit helped) · ~~TXG~~ (12/07 @ $59.78, +7.0%; $59.96, so the exit cost ≈ 5 pts vs IWM) · ~~APPN~~ (12/07 @ $56.21, +8.7%; $55.13 and back at rank 13, re-entry Mon 12/14): rank decay at W49.
- **VIA** (7 @ $48.44, Tech): Q3 beat 11/09, Q4 platform-rev guide +26–28%. Earnings 2027-02-26. Break: guide cut, dilution, secondary.
- ~~ELF~~ (rank decay 12/14 @ $117.01, +5.4%; $111.80 by 12/18, so the exit helped) · ~~CBRL~~ (rank decay 12/14 @ $66.63, −0.8%; $64.61 by 12/18, so the exit helped).
- ~~CAKE~~ (rank decay 11/30 @ $110.49, −5.8%; $108.53 by 12/04, so the exit helped) · ~~INTA~~ (rank decay 11/30 @ $45.00, +3.1%; $47.69 by 12/04, so the exit cost ≈ 5 pts vs IWM).
- ~~PAYS~~ (rank decay 11/23 @ $10.10, +7.7%; $11.15 by 11/27, so the exit cost ≈ 7 pts vs IWM).
- ~~GTLB~~ (stop 11/20 @ $43.365, −23.6%), ~~NSIT~~ / ~~PBF~~ / ~~OABI~~ / ~~REPL~~ (rank decay 11/16). Older exits: see archive.
- ✅ **CLOSED, do not carry forward (rule 39):** "CDNA 11/5 8-K" (a Form 144), "REPL FQ2 11/6" (a 10-Q/A), "REPL earnings 11/13 BMO" (no filing).


### Open escalations awaiting a user decision
**RESOLVED 2026-10-17 by the rank → judge rebuild:** #1 (8 slots at 12.5%: the floor needs 4–5 names, not
4/4 at max), #4 ($2B ceiling → $10B, IWM's range), #5 (midday −5% cut retired; 25% stop), #7 (the daily ntfy
now uses `agent_performance.py`, Rocket's own book from fills: +0.88 pts vs IWM since 7/20 on 10/16, which
matches the hand-built +0.93%). #2, #3 and #6 are advisory under the new process.
1. **Satellite floor arithmetic** — IWM cap LIFTED 2026-10-06 (Ben chose option 1). RULED 2026-10-06: per-slot cap (15%) and 50% floor stay UNCHANGED —
   no proven edge to size up (last 2 entries stopped out); revisit after >=8 closed satellite trades.
2. **Rebalance basis** (lesson 44). Now binding — IWM fills to the 90% line.
3. **ADV gate vs account size** (46f).
4. **$2B ceiling vs the +25% ladder** (13). It blocks CNXC and PRGS this week.
5. **Midday −5% cut vs stop distance** (67).
6. **`sip` data entitlement for premarket liquidity checks** (66).
7. 🆕 **Daily ntfy "Rocket vs IWM" is wrong (W41).** `portfolio_snapshot.py` computes it as 30% of the SHARED account vs
   the rebase, so it includes Bull's P&L. It printed +6.6–7.3% all week; the hand-built figure is **+0.93%**. Ask Ben whether
   to fix the script (a hand-built book carried by fills) or drop the line from the ntfy. Until then, never quote it.
8. 🆕 **HC sector cap vs the ledger (W45).** It is the first veto category with n ≥ 10: HC-cap VETO 5d **+7.79% (n=11, only 6 distinct names)** vs BUY −0.33% (12).
   At 10d it reverses: +2.59% (6) vs BUY +4.31% (8). OABI and CDNA were bought after the vetoes and are −1% / −9% since. It is a Hard Guardrail, so Ben decides.
   Recommendation: **no change yet.** Re-test at 20d with ≥10 distinct names.
   **RULED 2026-11-11 (desktop review, delegated): KEEP the 3-per-sector cap.** 6 distinct names over one window is
   not evidence (RESEARCH_GATES §1); the rule now needs ≥ 10 distinct vetoed names with 20-day results. The
   cap is also doing its risk job: on 11/5 the HC/Tech-heavy book fell ~7.1% vs IWM −4.6%. Revisit with the new
   scorecard (`w`/`names` columns) once the 20d cell has ≥ 10 names.

9. 🆕 **Buying past the exit line (W52).** The review says to replace a decayed name with the best-ranked one that passes, and to sell anything ranked worse than 25.
   With HC and Tech full, the best passing name was #32 (SBC, gone in a week) and is now #42 (ANF). Such a pick is due for sale the day it is bought.
   **Recommendation:** when no passing name ranks ≤ 25 and the floor is met, leave the slot in IWM. Evidence is one name (SBC), so nothing was changed.
10. 🆕 **EDGAR returns 403 to scripts, data.sec.gov included (12/22, 12/26).** The incorporation and dilution checks for new buys now rest on Yahoo's index and news. Rocket may not supply contact details, so Ben decides the route.

### Standing category kills (full detail in archive)
Crypto/treasury (31): BNC, DFDV, USDE, HYPD, ABTC, GEMI, QMLS, CYPH, FWDI, BKKT, UPXI, HSDT.
Non-US-incorporated (52c): KMTS, GLAS, NB, ADNT, DAVA. Liquidity: GLOO, TLYS, REF, OPTX,
SRZN, TTRX, IDT, TRAK, BSET. Pump/shell: GLND, GRML. **CLOSED:** PAAI (catalyst
falsified), PRTH (pinned deal), NUAI (mandated ATM), SCHL (miss + affirmed guide), PRME
(Gate A 9/25), MLKN (guide cut 9/22), XTND (undisclosed contract value, SPAC ADV).
