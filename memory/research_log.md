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
> The Week 50 board was archived on 2026-12-12, the Week 49 board on 2026-12-05, the Week 48 board on 2026-11-28, and the Week 47 board (11/16–11/19 daily notes, TXG/IOVA/PAYS/CBRL entry cards) was archived to `archive/research_log_history.md` on 2026-11-21.


## Watchlist — Week 51 (Mon 12/14 – Fri 12/18), built at the W50 review Sat 12/12  ← CURRENT

Book (12/11 close): 8 satellites ≈ 92.8% of a $2,849 slice. No IWM. Cash 7.2% (pooled). 12.5% cap ≈ **$356**. Weekly entry cap resets to **5**.
Ranking (`rank_screen.py --no-save`, **12/11 data**, 577 eligible): RCEL 1, CDNA 3, VIA 4, AMPL 8, ATRC 15, OPRT 23, **ELF 27, CBRL 186** → 2 replaced.
After the swaps: HC = CDNA/RCEL/ATRC (full). Tech = AMPL/VIA/APPN (full). Financial = OPRT. Industrials = MTW.

### Mon 12/14 — REPLACE CBRL → APPN (#13), ELF → MTW (#24). Status: WATCHING (added 2026-12-12)
**✅ Premarket re-check Mon 12/14 (Rocket):** `rank_screen.py` is still on **12/11 data** (same ranks as Saturday): APPN 13, MTW 24, CBRL 186, ELF 27. Both picks are **CONFIRMED WATCHING for 9:35**. `eligibility`: APPN $3.9B and MTW $828M, all gates PASS. EDGAR (data.sec.gov) since Saturday: APPN filed only Form 4s/144s (12/07–12/09, insider sales, not an offering); MTW's last filing is the 10-Q of 11/04. **No S-1/S-3/424B for either.** News: APPN had only the Barclays/Wells conferences (120% NRR); MTW had nothing new. HC stays full after the exits (CDNA/RCEL/ATRC). VETOs logged 12/14: XNCR 2, XERS 5, PEPG 7 (HC cap), SLN 6 (FAIL), NIQ 10, RSKD 11 (non-US incorporation), COTY 22 (judgment). BOX 18 and GDYN 21 are skipped under the Tech cap. **VIX 23.61 live / 23.25 close → full size; re-read at the open.**
**🚦 VIX gate (any routine placing the BUY applies it itself). VIX CLOSED 23.25 on Fri 12/11** → full size. 25–30 → half. > 30 → still sell both exits (rank decay is never VIX-gated), put the proceeds in IWM, and carry the buys forward.
**Premarket re-check:** re-run `rank_screen.py` on fresh data. If an exit name is back ≤ 25, the Saturday decision still stands (rank decay is weekly). If a pick fails a check, walk on down: FOSL 25 (Cons Cyc), ARHS 30 (Cons Cyc, DE), PRCH 33 (Financial). Tech is full after APPN (BOX 18, GDYN 21 are Tech). HC is full.
**Order:** cancel each exit's trailing stop, then `sell CBRL 5`, `sell ELF 3` (raw qty from `GET /v2/positions`). Log `candidate_ledger.py log CBRL EXIT "rank decay 186 > 25 at W50 review" --rank 186` and `... ELF EXIT "rank decay 27 > 25 at W50 review" --rank 27`. **One trade_log header per name** (rule 20b). Then make the BUYs, each with a 25% trailing stop and a logged BUY. Skip any name that opens >8% above its Friday close on no news.
1. **APPN #13 (Tech)**: Appian. **DE** (verified 11/21; the EDGAR JSON field is blank). It was sold 12/07 at rank 42 ($56.21) and is back at 13, so this is a re-entry, not a new idea. Filings since 10/15: 8-K 2.02 + 10-Q (11/05), 13G/A. **No S-1/S-3/424B.** News: CFO at Wells Fargo (12/07) and Barclays (12/09) conferences, Q3 net ARR expansion 120%. Earnings 2027-02-18. Fri close **$55.13** → `size APPN 55.09 41.32` = **6 sh** (11.6%). Break: guide cut, equity raise.
2. **MTW #24 (Industrials)**: Manitowoc. **WI** (EDGAR). Q3 (8-K 11/03): rev $613.8M +10.9%, full-year guide raised. Filings since 10/15: 8-K 2.02, 10-Q only. **No S-1/S-3/424B.** Analysts are bearish (2, "Strong Sell", $17.5 PT), which is not a veto. Earnings 2027-02-09. Fri close **$22.92** → `size MTW 22.92 17.19` = **14 sh** (11.3%). Break: guide cut, dilution. Rank 24 sits on the exit line, so expect it to churn (TESTING note in strategy.md).
- **Skipped while walking down (log as VETOs at Monday premarket against Monday's ranks):** XNCR 2 (HC cap; the binary interim is also still pending), XERS 5, PEPG 7, CERT 9, KOD 12 (HC cap), SLN 6 (FAIL non-US HQ), **NIQ 10 (Irish plc, EDGAR `L2`: hard veto)**, **RSKD 11 (Israel, EDGAR `L3`: hard veto)**. LILAK/LILA 14/16 and ENTX 20 FAIL. BOX 18, GDYN 21: Tech cap after APPN. **COTY 22: judgment VETO.** It fell −17% on 12/10 (4.34 → 3.61, Alpaca bars) with no dated cause, at $3.64 it is close to the $3 floor, and its strategic-review outcome is "expected by year-end 2026", an event that could pin the price or break it. Its incorporation also could not be verified (EDGAR field blank).
- **Binary events, held names and picks, W51:** none. Every name reports Feb–Mar 2027.
### Tue 12/15 premarket — 8 held, 0 open slots, no picks owed
- `rank_screen.py` (**12/14 data**, 567 eligible): RCEL 1, CDNA 3, VIA 4, AMPL 6, APPN 9, ATRC 13, OPRT 21, MTW 23. **All held ≤ 25.** Weekly entries 2/5. With no slots open, no picks and no VETOs are owed.
- Holdings check (9 searches + EDGAR submissions JSON since 12/08): **no thesis breaks.** RCEL 8-K 12/14 (5.02/7.01): a board swap only, Curnock Cook out 12/31 and Mark Foley in 1/1/27. OPRT 8-K 12/08 (5.02) + S-8 12/09: new-exec inducement RSUs (Chief Product, Chief Retail & Sales), not an offering. AMPL/APPN/ATRC: Form 4/144 only. CDNA/MTW: no filings. VIA: no CIK match in the script (ticker map); news shows only the planned CFO transition. No offering, going-concern, takeover or reverse split.
- Refill pool if a stop fires (HC full: CDNA/RCEL/ATRC; Tech full: AMPL/VIA/APPN): XNCR 2, XERS 5, CERT 7, PEPG 10, KOD 11, CON 16 and OABI 17 are all HC-capped. BOX 18 and RSKD 20 are Tech-capped (RSKD is also non-US). SLN 8, LILAK/LILA 12/14 and ENTX 15 FAIL. NIQ 19 is Irish (hard VETO). Ranks 22–35 (12/14): COTY 22 (the 12/14 judgment VETO stands), GDYN 24, PCTY 27, INTA 28, ALRM 31, YEXT 32 and QTWO 35 are Tech-capped. SGHT 25, ARDT 26 and SDGR 29 are HC-capped. ECO 33 FAILs (Greece). **First non-capped names: CBC 30 (Financial) and EXPO 34 (Industrials).** Both are outside 25 and unvetted (no news, EDGAR or incorporation check), so they need the full check if a slot opens.

### Wed 12/16 premarket — 8 held, 0 open slots, no picks owed
- `rank_screen.py` is still on **12/14 data** (the 12/15 bar was dropped as a feed gap; 570 eligible): RCEL 1, CDNA 3, VIA 4, AMPL 6, APPN 9, ATRC 13, OPRT 21, MTW 23. **All held ≤ 25.** Weekly entries 2/5. No slots, so no picks and no VETOs are owed.
- Holdings check (8 searches, no EDGAR pass today; the 12/15 EDGAR pass covered through 12/14): **no thesis breaks.** RCEL: added to the Russell 2000/3000 effective 12/14 (index flows, not a catalyst to trade on), plus the known board swap. CDNA: JPM conference (Jan). VIA: the planned CFO transition only. AMPL: 1 upgrade, nothing new. APPN: Barclays 12/09 (120% NRR). ATRC: Piper 12/01 only. OPRT: inducement RSUs (12/10), Noble conference **today** 1pm ET, $372M ABS (debt). MTW: nothing new. No offering, going-concern, takeover or reverse split.
- Refill pool unchanged from 12/15 (HC and Tech full; first non-capped: CBC 30 Financial, EXPO 34 Industrials, both unvetted).

### Thu 12/17 premarket — 8 held, 0 open slots, no picks owed
- `rank_screen.py` (**fresh 12/16 data**, 537 eligible): RCEL 1, VIA 2, CDNA 3, AMPL 5, APPN 7, ATRC 11, OPRT 21. ⚠️ **MTW: "NOT ELIGIBLE (volume < 300k)"**, so the ranker dropped it, while `market_data.py eligibility MTW` shows **avg volume 394,855 (PASS)**, $799M and earnings 2/09. The two tools use different volume windows. **Not a thesis break, and rank decay is weekly: the W51 review (Sat 12/19) decides.** If the ranker still drops it there, treat it as rank > 25 and replace it Monday. Weekly entries 2/5. No slots, so no picks and no VETOs are owed.
- Holdings check (8 searches): **no thesis breaks.** CDNA: new AlloHeme data in an ASH 2026 oral presentation (12/15; ACROBAT relapse detection), positive and not binary. RCEL: the board swap only (Foley in 1/1/27). VIA: the planned CFO transition only. OPRT: inducement RSUs (12/10) and the $372M ABS (debt). APPN: Barclays 12/09. ATRC: Piper 12/01. AMPL: nothing new. MTW: nothing new (Q3 raise 11/03). No offering, going-concern, takeover or reverse split.
- Refill pool if a stop fires (HC full: CDNA/RCEL/ATRC; Tech full: VIA/AMPL/APPN): XNCR 4, XERS 6, OABI 15, ARDT 16 and CON 19 are HC-capped. PCTY 12, BOX 14, GDYN 17 and RSKD 20 are Tech-capped. SLN 8, LILAK 10 and LILA 13 FAIL (non-US HQ). NIQ 18 is a hard VETO (Irish). **COTY 9 (Cons Def) is the first non-capped name**, under the standing 12/14 judgment VETO; re-check its news before using it. Beyond that: CBC/EXPO (unvetted).

### Fri 12/18 premarket — 8 held, 0 open slots, no picks owed
- `rank_screen.py` (**fresh 12/17 data**, 588 eligible): RCEL 1, VIA 2, APPN 5, CDNA 6, AMPL 8, ATRC 18, OPRT 21. ⚠️ **MTW is "NOT ELIGIBLE (volume < 300k)" for a second straight day**, while `eligibility MTW` still says in universe on all gates. **The W51 review (Sat 12/19) decides.** If the ranker still drops it, treat it as rank > 25 and replace it Monday. Weekly entries 2/5. No slots, so no picks and no VETOs are owed. Saved `ledger/ranks/2026-12-17.csv`.
- Holdings check (8 searches): **no thesis breaks.** RCEL: board swap only (Foley 1/1/27); cash-flow breakeven still expected in the Dec quarter. VIA: CFO transition only. CDNA: ASH AlloHeme data (12/15). AMPL: 1 upgrade, CEO derivative conversion (12/04). APPN: Barclays 12/09. ATRC: Piper 12/01. OPRT: inducement RSUs (12/10), $372M ABS (debt), board add (Unger 1/1/27). MTW: nothing new. No offering, going-concern, takeover or reverse split.
- **Refill pool for Monday (12/17 ranks; HC full: CDNA/RCEL/ATRC; Tech full: VIA/APPN/AMPL):** XNCR 3, XERS 4, ARDT 13 and CERT 19 are HC-capped. GDYN 11, RSKD 14, BOX 15, PCTY 16 and EPAM 17 are Tech-capped. LILAK 7, SLN 9 and LILA 10 FAIL (non-US HQ). NIQ 20 is a hard VETO (Irish). **COTY 12 (Cons Def) is the first non-capped name**, under the standing 12/14 judgment VETO ($3.61, near the $3 floor; strategic review due by year-end). Next: EXPO 26 (Industrials) and CBC 35 (Financial), both unvetted. If MTW is replaced, the W51 review must vet COTY afresh or go past rank 25.

### Held satellites — thesis cards (break = specific news, never price)
- **CDNA** (4 @ $86.10, HC): Q3 rev +39%, 3rd straight guide raise. Patent appeal heard 11/09 (≈$96M): no ruling found yet. Break: guide cut, Medicare/LCD hit, equity raise.
- **RCEL** (21 @ $16.54, HC, bought 12/07): AVITA Medical. Q3 rev +53%, FY26 guide raised to $92–94M; CMS RECELL physician codes effective 1/1/27. Earnings 2027-02-11. Break: guide cut, equity raise, reimbursement reversal. ⚠️ **Search trap:** "RCEL" queries return Vericel (VCEL). Search "AVITA Medical".
- **ATRC** (5 @ $63.68, HC, bought 12/07): AtriCure. Q3 rev +15%, profitable, FY26 guide $606–610M. ✅ **Rank driver found (W50):** ATRC jumped +23.9% on Fri 12/04 (53.28 → 65.98) when Edwards Lifesciences paused a rival device launch. The W49 card missed this; the buy came the session after the spike. Piper conference 12/01: open ablation up mid-teens YTD. Earnings 2027-02-16. Break: guide cut, dilution.
- **AMPL** (20 @ $17.15, Tech): Q3 rev +25%, FY guide +1.9%. Break: guide cut, equity raise.
- **OPRT** (31 @ $11.48, Financial, bought 12/07): Oportun. Q3 beat, FY26 outlook raised. The 11/30 $372M ABS is loan funding, not equity. Earnings 2027-02-25. Break: guide cut, NCO spike, equity raise.
- ~~IOVA~~ (12/07 @ $7.22, −6.2%; $6.50 by 12/11, so the exit helped) · ~~TXG~~ (12/07 @ $59.78, +7.0%; $59.96, so the exit cost ≈ 5 pts vs IWM) · ~~APPN~~ (12/07 @ $56.21, +8.7%; $55.13 and back at rank 13, re-entry Mon 12/14): rank decay at W49.
- **VIA** (7 @ $48.44, Tech): Q3 beat 11/09, Q4 platform-rev guide +26–28%. Earnings 2027-02-26. Break: guide cut, dilution, secondary.
- **ELF** (3 @ $111.06, Cons Def): FQ2 FY27 beat + raised FY outlook (11/04). **EXIT Mon 12/14: rank 27 at the W50 review.**
- ~~CAKE~~ (rank decay 11/30 @ $110.49, −5.8%; $108.53 by 12/04, so the exit helped) · ~~INTA~~ (rank decay 11/30 @ $45.00, +3.1%; $47.69 by 12/04, so the exit cost ≈ 5 pts vs IWM).
- **CBRL** (5 @ $67.16, Consumer): 11/19 meeting uncontested. **FQ1 FY27 (8-K 2.02, 12/02): beat, comps +5.8%, FY27 EBITDA guide raised +7.7% midpoint.** Next earnings ~2027-03-03. **EXIT Mon 12/14: rank 186 at the W50 review** (25 → 51 → 164 → 186 after the earnings pop faded, $75.03 → $67.59).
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

### Standing category kills (full detail in archive)
Crypto/treasury (31): BNC, DFDV, USDE, HYPD, ABTC, GEMI, QMLS, CYPH, FWDI, BKKT, UPXI, HSDT.
Non-US-incorporated (52c): KMTS, GLAS, NB, ADNT, DAVA. Liquidity: GLOO, TLYS, REF, OPTX,
SRZN, TTRX, IDT, TRAK, BSET. Pump/shell: GLND, GRML. **CLOSED:** PAAI (catalyst
falsified), PRTH (pinned deal), NUAI (mandated ATM), SCHL (miss + affirmed guide), PRME
(Gate A 9/25), MLKN (guide cut 9/22), XTND (undisclosed contract value, SPAC ADV).
