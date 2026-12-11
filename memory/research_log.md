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
> The Week 49 board was archived on 2026-12-05, the Week 48 board on 2026-11-28, and the Week 47 board (11/16–11/19 daily notes, TXG/IOVA/PAYS/CBRL entry cards) was archived to `archive/research_log_history.md` on 2026-11-21.


## Watchlist — Week 50 (Mon 12/07 – Fri 12/11), built at the W49 review Sat 12/05  ← CURRENT

Book (12/04 close): 8 satellites ≈ 93.7% of a $2,987 slice. No IWM. Cash 6.3% (pooled). 12.5% cap ≈ **$373**. Weekly entry cap resets to **5**.
Ranking (`rank_screen.py --no-save`, **12/04 data**, 684 eligible): CDNA 1, VIA 7, ELF 9, CBRL 18, AMPL 23, **APPN 42, TXG 45, IOVA 162** → 3 replaced.
After the swaps: HC = CDNA/RCEL/ATRC (full). Tech = AMPL/VIA. Financial = OPRT. Consumer Cyclical = CBRL. Consumer Defensive = ELF.

### Mon 12/07 — REPLACE IOVA → RCEL (#2), TXG → ATRC (#4), APPN → OPRT (#8). Status: WATCHING (added 2026-12-05)
**🚦 VIX gate (any routine placing the BUY applies it itself). VIX CLOSED 21.67 on Fri 12/04** → full size. 25–30 → half. > 30 → still sell the 3 exits (rank decay is never VIX-gated), put the proceeds in IWM, and carry the buys forward.
**Premarket re-check:** re-run `rank_screen.py` on fresh data. If an exit name is back ≤ 25 on the new file, the Saturday decision still stands (rank decay is weekly). If a pick fails a check, take the next one down from the table in `weekly_reviews/2026-W49.md` (HC cap applies: CON 6, AVAH 10, VSTM 11 are HC; non-HC: HGTY 12 Financial, BLKB 16 Tech, ANF 19 Cons Cyc).
**Order:** cancel each exit's trailing stop, then `sell IOVA 44`, `sell TXG 6`, `sell APPN 6` (raw qty from `GET /v2/positions`). Log `candidate_ledger.py log IOVA EXIT "rank decay 162 > 25 at W49 review" --rank 162`, `... TXG EXIT "rank decay 45 > 25 at W49 review" --rank 45`, `... APPN EXIT "rank decay 42 > 25 at W49 review" --rank 42`. **One trade_log header per name** (rule 20b). Then make the BUYs, each with a 25% trailing stop and a logged BUY. Skip any name that opens >8% above its Friday close on no news.
1. **RCEL #2 (HC)**: AVITA Medical. **DE** (EDGAR 12/05). Q3 (8-K 2.02 11/05): rev +53%, FY26 guide raised to $92–94M, cash-flow breakeven targeted Q4. CMS finalized RECELL physician payment codes 11/04 (effective 1/1/27). Filings since 10/20: 8-K 2.02, 10-Q, 8-K 7.01 ×2, Form 4 (12/02). **No S-1/S-3/424B.** Earnings 2027-02-11. Fri close **$16.16** → `size RCEL 16.16 12.12` = **22 sh** (11.9%). Break: guide cut, equity raise, reimbursement reversal.
2. **ATRC #4 (HC)**: AtriCure. **DE**. Q3 (8-K 2.02 11/03): rev $154.5M +15.0%, GM 77.3% (+180bp), net income $4.1M. FY26 guide rev $606–610M, adj EBITDA $91–94M (raise size unverified; rule 5 advisory). Since the 10-Q: Forms 4/144 only (insider sales). **No S-1/S-3/424B.** Earnings 2027-02-16. Fri close **$66.02** → `size ATRC 66.02 49.52` = **5 sh** (11.1%). Break: guide cut, dilution.
3. **OPRT #8 (Financial)**: Oportun. **DE**. Q3 (8-K 2.02 11/03): beat, FY26 outlook raised (rev $955M, adj EPS $1.60–1.70), first y/y revenue growth since Q4 2023, NCO 10.6%. **8-K 11/24 read:** Item 2.03 = $372M 2026-B ABS securitization (normal loan funding, not equity), Item 5.02 = director added from 1/1/27. **No S-1/S-3/424B.** Earnings 2027-02-25. Fri close **$11.39** → `size OPRT 11.39 8.54` = **31 sh** (11.8%). Break: guide cut, credit deterioration (NCO spike), equity raise.
- **VETOs owed Monday** (top 8 not held, logged at premarket against Monday's ranks): **XNCR 3: binary event.** The Q3 PR has the XENITH-UC Ph2b blinded interim "around year-end 2026", inside the 10-trading-day window. SLN 5 (FAIL non-US HQ). CON 6 (HC cap after the RCEL/ATRC buys).
- **Binary events, held names and picks, W50:** none (all report Feb–Mar 2027).
- **✅ Premarket re-check Mon 12/07 (04:20 ET):** `rank_screen.py` is still on **12/04 data** (686 eligible), the same file as Saturday's: RCEL 2, ATRC 4, OPRT 8 all gate OK, and the exits are still APPN 42, TXG 45, IOVA 162. News (1 search each): nothing new since Saturday. RCEL's latest is the Q3 beat-and-raise. ATRC's latest is the first dual-energy PFA/RFA patients. OPRT's latest is the 11/30 $372M ABS (loan funding) and the Unger board seat. No offering, going-concern, takeover or reverse split. **All 3 stay WATCHING.** VETOs logged 12/07: XNCR 3 (binary), SLN 5 (FAIL non-US HQ), CON 6 (HC cap).
- **VIX at premarket: 22.02 LIVE** (21.67 close 12/04), between 22 and 25, so full size under the premarket rule (>25 half, >30 no new longs). `macro`'s footer says ">22 = pause new entries", which conflicts with CLAUDE.md. **market_open: re-read the VIX before buying and apply the routine's own gate.**
- **⚠️ W50 calendar:** **FOMC decision Wed 12/09** (a 25bp HIKE is widely expected), so **no entries Wednesday** (rule 29). CPI is Thu 12/10. Monday's buys are not affected.
- **Premarket Tue 12/08 (06:20 ET), 12/07 data, 648 eligible:** CDNA 1, RCEL 3, ATRC 5, VIA 8, ELF 13, OPRT 14, AMPL 20, **CBRL 25 (at the edge)**. All 8 held are ≤ 25, so 0 open slots and no picks or VETOs owed. The W50 entry count is 3/5. Not held in the top 8: XNCR 2 (binary), SLN 4 (FAIL non-US HQ), CERT 6 (HC, and HC is full), CON 7 (HC full). **Watch CBRL at the W50 review.** Non-HC refill pool if it decays: HGTY 9 (Financial), NIQ 12 (VERIFY HQ), COTY 17 (Cons Def), CRCT 18 (Tech).
- **Premarket Wed 12/09 (06:20 ET), 12/08 data, 643 eligible:** CDNA 1, RCEL 2, VIA 7, ATRC 8, AMPL 10, ELF 13, OPRT 18, **CBRL 51 (past 25; it was 25 yesterday)**. Rank decay is weekly, so the **W50 review (Sat 12/12) decides CBRL**. There is no action before then. 0 open slots, so no picks and no VETOs owed. W50 entries 3/5. Not held in the top 8: XNCR 3 (binary), SLN 4 (FAIL non-US HQ), CERT 5 (HC, full), XERS 6 (HC, full). **Non-HC refill pool if CBRL exits:** NIQ 12 (VERIFY HQ), COTY 17→14 (Cons Def), HGTY 15 (Financial), ARHS 17 (Cons Cyc), APPN 19 (Tech; exited 12/07, so re-entry is allowed but note the churn), YEXT 20 (Tech). **FOMC decision today, so no entries today (rule 29).**
- CBRL (held): one search result quotes the FY27 adj EBITDA guide as "$180–200M". That is the **prior** guide. The 12/02 8-K ex-99.1 (read 12/03) says $195–210M. Not a break.
- VIA (held): CFO Clara Fain is stepping down, and Co-COO Alex Lavoie succeeds her effective 2027-03-02. This is a planned succession and not a thesis break.
- **Premarket Thu 12/10 (06:20 ET), 12/09 data, 660 eligible:** CDNA 2, RCEL 3, VIA 5, AMPL 9, ATRC 12, ELF 16, OPRT 18, **CBRL 164 (25 → 51 → 164)**. The W50 review (Sat 12/12) decides CBRL; nothing before then. 0 open slots, so no picks and no VETOs owed. W50 entries 3/5. Not held in the top 8: XNCR 1 (binary), SLN 4 (FAIL non-US HQ), CERT 6, XERS 7, **KOD 8** (all HC, and HC is full). **Non-HC refill pool if CBRL exits:** NIQ 10 (VERIFY HQ), COTY 11 (Cons Def), ARHS 14 (Cons Cyc, same sector as CBRL), MTW 19 (Industrials). HGTY/APPN/YEXT have dropped out of the top 20. Re-check them on the review's own run.
- Holdings check 12/10 (8 searches): no thesis breaks. The results are the same items as 12/07–12/09: CDNA Q3 and KOAR, still no appeal ruling; AVITA PermeaDerm and the CMS codes; VIA CFO succession; AMPL Q3 and MCP/AI agents; ATRC Piper conference; OPRT ABS and the Unger seat; ELF "Bull of the Day"; CBRL FQ1 beat-and-raise. The CBRL result again quotes the old $180–200M guide (the 8-K says $195–210M). No offering, going-concern, takeover or reverse split.
- **Premarket Fri 12/11 (06:20 ET), 12/10 data, 582 eligible:** RCEL 1, CDNA 3, VIA 4, AMPL 9, ATRC 18, OPRT 19, **ELF 28 ⚠️ (16 → 28; past 25 for the first time)**, **CBRL 186 (25 → 51 → 164 → 186)**. The W50 review (Sat 12/12) decides both on its own run; rank decay is weekly. 0 open slots, so no picks and no VETOs owed. W50 entries 3/5. Not held in the top 8: XNCR 2 (binary), SLN 5 (FAIL non-US HQ), CERT 6 and XERS 7 (HC full), NIQ 8 (VERIFY HQ). **Refill pool if CBRL/ELF exit** (HC full; Tech has 1 slot left): NIQ 8 (VERIFY HQ), COTY 11 (Cons Def), APPN 17 (Tech, exited 12/07), YEXT 20 (Tech). LILA/LILAK FAIL Bermuda, ENTX FAIL Israel. **⚠️ VIX closed 26.23 on 12/10 (25.74 live), above 25, so Monday's buys go half size unless VIX is back under 25 at the open.**
- Holdings check 12/11 (8 searches): no thesis breaks. CDNA: conferences, FY26 guide $520–530M, still no appeal ruling. AVITA (RCEL): only stale 2025/Jan-26 items. VIA: analyst/quote pages only. AMPL: Q3 and the UBS conference. ATRC: Piper conference. OPRT: Sidoti 12/09 and Noble 12/16 conferences, ABS, Unger seat. ELF: "Bull of the Day" and the FQ2 beat-and-raise. CBRL: FQ1 beat-and-raise and the $0.25 dividend; the result again quotes the **old** $180–200M guide (8-K: $195–210M). No offering, going-concern, takeover or reverse split.

### Held satellites — thesis cards (break = specific news, never price)
- **CDNA** (4 @ $86.10, HC): Q3 rev +39%, 3rd straight guide raise. Patent appeal heard 11/09 (≈$96M): no ruling found yet. Break: guide cut, Medicare/LCD hit, equity raise.
- **RCEL** (21 @ $16.54, HC, bought 12/07): AVITA Medical. Q3 rev +53%, FY26 guide raised to $92–94M; CMS RECELL physician codes effective 1/1/27. Earnings 2027-02-11. Break: guide cut, equity raise, reimbursement reversal. ⚠️ **Search trap:** "RCEL" queries return Vericel (VCEL). Search "AVITA Medical".
- **ATRC** (5 @ $63.68, HC, bought 12/07): AtriCure. Q3 rev +15%, profitable, FY26 guide $606–610M. Piper conference 12/01: open ablation up mid-teens YTD. Earnings 2027-02-16. Break: guide cut, dilution.
- **AMPL** (20 @ $17.15, Tech): Q3 rev +25%, FY guide +1.9%. Break: guide cut, equity raise.
- **OPRT** (31 @ $11.48, Financial, bought 12/07): Oportun. Q3 beat, FY26 outlook raised. The 11/30 $372M ABS is loan funding, not equity. Earnings 2027-02-25. Break: guide cut, NCO spike, equity raise.
- ~~IOVA~~ (12/07 @ $7.22, −6.2%) · ~~TXG~~ (12/07 @ $59.78, +7.0%) · ~~APPN~~ (12/07 @ $56.21, +8.7%): rank decay at W49.
- **VIA** (7 @ $48.44, Tech): Q3 beat 11/09, Q4 platform-rev guide +26–28%. Earnings 2027-02-26. Break: guide cut, dilution, secondary.
- **ELF** (3 @ $111.06, Cons Def): FQ2 FY27 beat + raised FY outlook (11/04). Earnings 2027-02-03. Break: guide cut, dilution, tariff margin reset.
- ~~CAKE~~ (rank decay 11/30 @ $110.49, −5.8%; $108.53 by 12/04, so the exit helped) · ~~INTA~~ (rank decay 11/30 @ $45.00, +3.1%; $47.69 by 12/04, so the exit cost ≈ 5 pts vs IWM).
- **CBRL** (5 @ $67.16, Consumer): 11/19 meeting uncontested. **FQ1 FY27 (8-K 2.02, 12/02): beat, comps +5.8%, FY27 EBITDA guide raised +7.7% midpoint.** Next earnings ~2027-03-03. Break: guide cut, issuance, contested-control event.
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
