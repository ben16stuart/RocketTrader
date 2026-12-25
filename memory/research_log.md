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
> The Week 51 board was archived on 2026-12-19, the Week 50 board on 2026-12-12, the Week 49 board on 2026-12-05, the Week 48 board on 2026-11-28, and the Week 47 board (11/16–11/19 daily notes, TXG/IOVA/PAYS/CBRL entry cards) was archived to `archive/research_log_history.md` on 2026-11-21.


## Watchlist — Week 52 (Mon 12/21 – Thu 12/24; Fri 12/25 holiday), built at the W51 review Sat 12/19  ← CURRENT

Book (12/18 close): 8 satellites ≈ 94.3% of a $2,919 slice. No IWM. Cash 5.7% (pooled $858). 12.5% cap ≈ **$365**. Weekly entry cap resets to **5**.
Ranking (`rank_screen.py --no-save`, **12/18 data**, 614 eligible): RCEL 1, VIA 2, APPN 3, CDNA 5, AMPL 6, ATRC 17, **OPRT 35, MTW 82** → 2 replaced.
After the swaps: HC = RCEL/CDNA/ATRC (full). Tech = VIA/APPN/AMPL (full). Industrials = EXPO/SBC. Financial = none.

### Mon 12/21 — REPLACE MTW → EXPO (#20), OPRT → SBC (#32). Status: WATCHING (added 2026-12-19)
**✅ Re-confirmed at Mon 12/21 premarket:** `rank_screen.py` is still on **12/18 data** (613 eligible): same ranks (EXPO 20, SBC 32, MTW 82, OPRT 35). EDGAR (data.sec.gov) since Friday: **EXPO** last filing a Form 4 (11/25); **SBC** nothing after the 12/17 8-K. No S-1/S-3/424B for either; both **DE**. News: EXPO nothing new; SBC only December conferences and the 12/17 director appointments (S-3 shelf of up to $50M effective since 12/30/2025, no takedown). **VIX 17.71 live (17.39 close 12/18) → full size.** Holdings check: no thesis breaks. Top-8/≤25 skips logged as VETOs today (18 rows). **Sizing fix:** EXPO's Fri 12/18 settled close is **$94.04** (ranker CSV + `eligibility`), not $93.00 → `size EXPO 94.04 70.53` = **3 sh** (9.6%). SBC `size SBC 6.46 4.85` = **54 sh** (11.9%). ⚠️ SBC float is only 18% of shares (controlling holder) and avg volume 300.8k sits right at the 300k floor: fine for 54 sh, but watch the open spread. **Thu 12/24 closes at 1pm ET (confirmed); Fri 12/25 closed.**
**🚦 VIX gate (the routine placing the BUY applies it itself). VIX CLOSED 17.39 on Fri 12/18** → full size. 25–30 → half. > 30 → still sell both exits (rank decay is never VIX-gated), put the proceeds in IWM, and carry the buys forward.
**Premarket re-check:** re-run `rank_screen.py` on fresh data. The exits stand even if MTW/OPRT bounce back ≤ 25 (rank decay is weekly). If a pick fails a check, walk on down: **ARHS 34** (Cons Cyc, DE, vetted below), then SLDE 40 (Financial, unvetted). Tech and HC are full.
**Order:** cancel each exit's trailing stop (MTW dcbe4dbd…, OPRT 98a878e7…), then `sell MTW 15`, `sell OPRT 31` (raw qty from `GET /v2/positions`). Log `candidate_ledger.py log MTW EXIT "rank decay 82 > 25 at W51 review" --rank 82` and `... OPRT EXIT "rank decay 35 > 25 at W51 review" --rank 35`. **One trade_log header per name** (rule 20b). Then the BUYs, each with a 25% trailing stop and a logged BUY. Skip any name that opens >8% above its Friday close on no news. Proceeds (~$687) cover both buys (~$624); no IWM sale needed.
1. **EXPO #20 (Industrials)**: Exponent (engineering/scientific consulting). **DE** (EDGAR). Q3 (8-K 2.02, 10/29): rev $173.7M +18.1% vs $155.5M consensus; FY26 net-rev growth guide 10–11% and EBITDA margin outlook raised to 28–28.3%. UBS turned more constructive (consumer-electronics demand). $0.31 dividend paid 12/18. Filings since 10/15: 8-K 2.02, 10-Q, Form 4/144 only. **No S-1/S-3/424B.** Earnings 2027-02-04. Fri close **$94.04** (corrected 12/21) → `size EXPO 94.04 70.53` = **3 sh** (9.6%; the 12.5% cap binds at 3). Break: guide cut, loss of a major litigation/regulatory client line.
2. **SBC #32 (Industrials per ranker; aesthetic-clinic franchisor, operations mostly Japan)**: SBC Medical Group Holdings. **DE**, HQ Irvine CA (EDGAR). The 12/17 8-K (1.01/5.02/7.01) is two independent-director appointments effective 1/1/27, not a deal. Filings since 10/15: 8-K 2.02 + 10-Q (11/13), 8-K 8.01 (11/19), 8-K (12/17). **No S-1/S-3/424B since 10/15.** ⚠️ It has an older effective S-3 shelf (with a $20M buyback announced alongside); a shelf alone is not a veto, a takedown within 30 days would be. Earnings 2027-03-25. Fri close **$6.39** → `size SBC 6.39 4.79` = **54 sh** (11.8%). Break: shelf takedown/offering, guide cut, controlling-holder sale. Premarket: one news search to confirm no takedown since Friday.
- **Alternate: ARHS #34 (Cons Cyc)**: Arhaus. **DE** (EDGAR). Q3: comparable written sales +13.9%, no long-term debt, $318M cash; Q4 rev guide $398–418M vs $393M consensus. Filings since 10/15: 8-K 2.02 + 10-Q (11/05), 8-K 7.01 (12/14, new CMO), Form 4/144. No S-1/S-3/424B. Fri close $10.91 → `size ARHS 10.91 8.18` = **32 sh** (12.0%).
- **Skipped while walking down (log as VETOs at Monday premarket against Monday's ranks):** XERS 4, XNCR 7 (also the pending XENITH-UC interim), CERT 13, AZTA 22, HAE 23 (HC cap). GDYN 10, RSKD 11 (also Israel, hard veto), BOX 12, BLKB 16, EPAM 18, PCTY 19, ALRM 21, INTA 24, BILL 25 (Tech cap). SLN 9, LILAK 14, LILA 15 (FAIL non-US HQ). **COTY 8: judgment VETO, renewed.** The 12/10 −17% now has a cause: a Goldman downgrade to Sell (high debt, share losses, the coming loss of the Gucci license). Fri close **$3.61**, within 20% of the $3 floor, and the strategic-review outcome is due "by end of calendar 2026" (≤ 10 trading days): an event that could pin or break the price. Ranks 26–31 are Tech/HC-capped or NIQ 27 (Irish, hard veto).
- **Binary events, held names and picks, W52:** none. Every name reports Feb–Mar 2027. Short holiday week: markets closed Fri 12/25; Thu 12/24 is likely an early 1pm close (confirm at premarket).

### Tue 12/22 premarket — 8/8 held, 0 open slots, so no picks and no VETOs owed (added 2026-12-22)
- Ranks (`rank_screen.py`, **12/21 data**, 627 eligible): RCEL 1, VIA 2, CDNA 3, APPN 4, AMPL 6, ATRC 13, EXPO 18, **SBC 68** (was 32). SBC's price barely moved ($6.46 → $6.43); its 6-1 return fell from +113% to +82% as the window rolled. Rank decay is weekly, so **no action now**. The W52 review decides.
- **No thesis breaks** in 8 news searches. Filings came from Yahoo's index: since 12/01 only RCEL 12/14, VIA 12/03 and SBC 12/17 8-Ks (board/officer changes). ⚠️ EDGAR returned 403 to scripts today, and Yahoo's index may omit prospectus forms (424B/S-3), so **"no offering" rests on news + Yahoo, not EDGAR**.
- **If a stop fires:** HC and Tech drop to 2 only if the stopped name is in that sector. Highest-ranked names outside HC/Tech with no known veto: VNT, SLDE 38, ARHS 47 (vetted 12/19; re-check). VNT and SLDE are unvetted. COTY 10 keeps its judgment VETO until the strategic review resolves.

### Wed 12/23 premarket — 8/8 held, 0 open slots, so no picks and no VETOs owed (added 2026-12-23)
- Ranks: `rank_screen.py` is on **12/21 data** (629 eligible; the 12/22 bar was dropped as a feed gap), so this is **not a fresh read**: RCEL 1, VIA 2, CDNA 3, APPN 4, AMPL 6, ATRC 13, EXPO 18, **SBC 68** (→ W52 review; rank decay is weekly).
- **No thesis break found** in one news search per name (CDNA got three). **CDNA −7.2% on 12/22 (92.89 → 86.16): no cause found.** Volume was ordinary (1.41M vs 1.3–2.5M on most recent days; 12/18 was 8.9M). Seen: insider sales (reported 12/18–12/21) and TD Cowen starting at Buy, $110. No patent-appeal ruling found. Midday: re-check CDNA for an offering or LCD news.
- ⚠️ EDGAR returned 403 for CDNA (the only name tried). Yahoo's filing index shows nothing new since the 12/17 SBC 8-K, but may omit 424B/S-3, so **"no offering" rests on news + Yahoo, not EDGAR**.
- **If a stop fires:** use the 12/22 refill note above (SLDE, ARHS, VNT; all need checks before a buy).

### Thu 12/24 premarket — 8/8 held, 0 open slots, so no picks and no VETOs owed (added 2026-12-24)
- Ranks (`rank_screen.py`, **fresh 12/23 data**, 619 eligible): RCEL 1, VIA 2, APPN 3, AMPL 6, CDNA 7, ATRC 13, EXPO 19. **SBC: NOT ELIGIBLE** (avg volume 299,211 vs the 300k floor, in both the ranker and `eligibility`; it ranked 68 on 12/21 data). Weekly rule → **the W52 review decides; replacement likely Mon 12/28.**
- **No thesis break found** (one news search per name). **CDNA fell again, −4.1% on 12/23 (86.16 → 82.67), about −11% in two sessions, and still no cause found.** Midday: re-check. Its 25% stop is live.
- Filings: Yahoo's index shows nothing new since the 12/17 SBC 8-K. It may omit 424B/S-3 and EDGAR was not tried today, so "no offering" rests on news + Yahoo.
- **W52 review, SBC replacement pool** (HC and Tech full): COTY 11 (standing judgment VETO until the strategic review resolves), VNT 36, FCN 39, SLDE 44, ARHS 90 (was 34 on 12/18). Sectors, incorporation and dilution are unchecked for VNT, FCN and SLDE.

### Fri 12/25 premarket — MARKET CLOSED (Christmas). 8/8 held, 0 open slots, so no picks and no VETOs owed (added 2026-12-25)
- Ranks (`rank_screen.py`, **fresh 12/24 data**, 627 eligible): RCEL 1, VIA 2, APPN 3, CDNA 7, AMPL 11, ATRC 15, EXPO 21. **SBC still NOT ELIGIBLE** (avg volume 299,004 vs the 300k floor; `eligibility` agrees). The W52 review decides; if replaced, Mon 12/28.
- **No thesis break found** (one news search per name; filings not checked). CDNA's two-day drop is still unexplained. SBC: its $20M buyback authorization runs out 12/31/2026.
- **SBC replacement pool, corrected** (HC and Tech full). ⚠️ **VNT (17) is Technology per the ranker, so it is capped**; the 12/22–12/24 notes wrongly listed it as available. COTY 8 keeps its judgment VETO (strategic review due by year-end). ECO 14 FAIL (Greece). **No unvetoed name outside HC/Tech ranks ≤ 25.** Next down: ADT 41 (Industrials), ANF 42 (Cons Cyc), FOSL 57, FIGS 60, ASO 62 (Cons Cyc), HGTY 61, CBC 63 (Financial), FCN 66 (Industrials), SLDE 71 (Financial). ARHS is down to 103. OPRT 47 was just sold on rank decay. Sectors are from Yahoo; incorporation, dilution and news are unchecked for all of these.

### Held satellites — thesis cards (break = specific news, never price)
- **CDNA** (4 @ $86.10, HC): Q3 rev +39%, 3rd straight guide raise. Patent appeal heard 11/09 (≈$96M): no ruling found yet. Break: guide cut, Medicare/LCD hit, equity raise.
- **RCEL** (21 @ $16.54, HC, bought 12/07): AVITA Medical. Q3 rev +53%, FY26 guide raised to $92–94M; CMS RECELL physician codes effective 1/1/27. Earnings 2027-02-11. Break: guide cut, equity raise, reimbursement reversal. ⚠️ **Search trap:** "RCEL" queries return Vericel (VCEL). Search "AVITA Medical".
- **ATRC** (5 @ $63.68, HC, bought 12/07): AtriCure. Q3 rev +15%, profitable, FY26 guide $606–610M. ✅ **Rank driver found (W50):** ATRC jumped +23.9% on Fri 12/04 (53.28 → 65.98) when Edwards Lifesciences paused a rival device launch. The W49 card missed this; the buy came the session after the spike. Piper conference 12/01: open ablation up mid-teens YTD. Earnings 2027-02-16. Break: guide cut, dilution.
- **AMPL** (20 @ $17.15, Tech): Q3 rev +25%, FY guide +1.9%. Break: guide cut, equity raise.
- **APPN** (6 @ $56.80, Tech, re-bought 12/14): Q3 net ARR expansion 120%. Earnings 2027-02-18. Break: guide cut, equity raise.
- **EXPO** (3 @ $94.78, Industrials, bought 12/21): Exponent. Q3 rev +18.1%, FY26 guide raised. Earnings 2027-02-04. Break: guide cut, loss of a major client line.
- **SBC** (53 @ $6.55, Industrials per ranker, bought 12/21): SBC Medical. $20M buyback; S-3 shelf, no takedown found. Earnings 2027-03-25. Break: shelf takedown/offering, guide cut, controlling-holder sale.
- ~~MTW~~ (rank decay 12/21 @ $23.41, +0.9%).
- ~~OPRT~~ (rank decay 12/21 @ $10.80, −5.9%).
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

### Standing category kills (full detail in archive)
Crypto/treasury (31): BNC, DFDV, USDE, HYPD, ABTC, GEMI, QMLS, CYPH, FWDI, BKKT, UPXI, HSDT.
Non-US-incorporated (52c): KMTS, GLAS, NB, ADNT, DAVA. Liquidity: GLOO, TLYS, REF, OPTX,
SRZN, TTRX, IDT, TRAK, BSET. Pump/shell: GLND, GRML. **CLOSED:** PAAI (catalyst
falsified), PRTH (pinned deal), NUAI (mandated ATM), SCHL (miss + affirmed guide), PRME
(Gate A 9/25), MLKN (guide cut 9/22), XTND (undisclosed contract value, SPAC ADV).
