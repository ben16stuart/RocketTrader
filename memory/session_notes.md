# Session Notes

Running log of recent sessions. Keep the last 3–5 entries here.
Archive entries older than 7 days to `memory/archive/session_notes_YYYY-MM.md` during weekly_review.

## 2026-12-25 — MARKET_CLOSE (market closed) — no trades

- No fills, no rebalance owed (no IWM), 8/8 stops open, satellites 91.3% (floor met), cash 8.7%, books balanced. ntfy sent.
- The ntfy "today" line (+0.00% vs IWM -0.06%, green) is not a real session: `daily_notify.py` has no holiday check. `benchmark-today` also printed +0.49% (not today's).
- Next: W52 weekly review Sat 12/26 (SBC rank/volume eligibility); market reopens Mon 12/28.

---
## 2026-12-25 — MIDDAY (market closed) — no trades

- Clock closed, next open Mon 12/28 9:30 ET. All 8 satellite 25% stops open. No slot, no orders. News searches skipped: premarket ran them today and nothing can trade before Monday. No ntfy.

---
## 2026-12-25 — MARKET_OPEN (market closed) — no orders possible

- Alpaca clock: closed, next open Mon 12/28 9:30 ET. No trades, no stops fired, all 8 satellite stops open, books balanced. 8/8 held. No ntfy.

---
## 2026-12-25 — PREMARKET (Friday, MARKET CLOSED for Christmas) — 8 held, 0 open slots, no thesis break found

- Alpaca calendar: closed today, next open **Mon 12/28 9:30 ET**. Nothing to place at 9:35; later routines today have nothing to trade.
- Book: 8 satellites, 91.3% of the $2,936 slice (12/24 closes). No IWM, cash 8.7%. **Floor met.** Weekly entries 2/5. All 8 stops open. Books balanced. Week: own book −0.69% vs IWM +0.41% (snapshot; the 12/24 close note had −0.48%).
- Ranker on fresh 12/24 data: seven holdings rank ≤ 21; **SBC still ineligible (ADV 299k)** → W52 review Sat 12/26. The replacement pool is thin: nothing unvetoed outside HC/Tech ranks ≤ 25, and VNT turns out to be Tech (capped). See research_log.
- Macro (12/24 closes): VIX 14.82 → full size. 8 searches. No trades. No ntfy.

---
## 2026-12-24 — MARKET_CLOSE (ran after the 1pm ET close) — no trades; held all 8

- No fills; all 8 25% stops open. Satellites 91.4% (floor met), no IWM, no rebalance owed, cash 8.6%.
- Own book +0.59% vs IWM +0.42%; week -0.48% vs +0.41%. ntfy sent.
- Next: Fri 12/25 closed; W52 weekly review Sat 12/26 (SBC rank/volume eligibility).

---
## 2026-12-24 — MIDDAY (12:15 ET, 1pm close) — no trades; 8/8 held, all stops open

- All 8 25% stops verified open (`GET /v2/orders?status=open`); nothing closed today, no slot, no refill. Satellites ~91.5% (floor met). Own book today +0.61% vs IWM +0.64%; loss cap OK.
- News (8 searches): no offering, ATM, going-concern, failed trial, guide cut or takeover surfaced. Search results only, filings not checked. CDNA $83.05 (+0.5% vs 82.67 settled); re-check done, the 12/22 drop remains unexplained. No ntfy.

---
## 2026-12-24 — MARKET_OPEN — no trades; 8/8 held, no stops fired

- No WATCHING picks, 0 open slots. 9:45 ET: no orders closed since the 12/23 close, all 8 satellite stops open, books balanced, satellites 91.8% (floor met), cash 8.2%, weekly entries 2/5. Own book today +1.16% vs IWM +0.59% (live, intraday). CDNA $83.22 (+0.7% vs 82.67 settled): midday re-check still owed. 1pm ET close. No ntfy.

---
## 2026-12-24 — PREMARKET (Thursday, Week 52 day 4, 1pm ET close) — 8 held, 0 open slots, no thesis break found; SBC now ineligible on volume

- Book: 8 satellites (AMPL, APPN, ATRC, CDNA, EXPO, RCEL, SBC, VIA), 91.2% of the $2,929 slice (snapshot 11:20 UTC). No IWM, cash 8.8%. **Floor met.** Weekly entries 2/5. All 8 stops open. Books balanced. No orders planned for 9:35.
- Ranker on fresh 12/23 data: seven holdings rank ≤ 19; **SBC NOT ELIGIBLE (ADV 299k)** → W52 review. CDNA −4.1% on 12/23 after −7.2% on 12/22, no cause found; midday re-check.
- ⚠️ **Correction to the 12/23 day figures.** The close logged own book −1.49% vs IWM −0.29%. `macro` now shows IWM **+0.45%** on 12/23 (265.58 → 266.77); −0.3% is the move from the 12/21 close (267.59). From the snapshot's settled closes, our 8 names lost ≈ $25 (**≈ −0.9%**), not −$44. Likely cause: the 12/22 bar was missing from the feed, so "TODAY" spanned two sessions (inferred, script not checked). Wednesday was still a bad day, ≈ −1.3 pts vs IWM. The loss cap was never close.
- Macro: VIX 15.58 live (15.68 close) → full size. RTY +0.25%. **Market closes 1pm ET today; closed Fri 12/25.** A `market_close` run at its usual time lands after the bell: no rebalance is owed (no IWM), but nothing could trade. 9 searches. No trades. No ntfy.

---
## 2026-12-23 — MARKET_CLOSE — no trades; held all 8

- Satellites 91.3% (floor met), no IWM (target_core <= 0, no rebalance), cash 8.7%. No orders closed today; all 8 25% stops open.
- Own book -1.49% vs IWM -0.29%. Since 7/20 +1.16% vs IWM -8.72% (+9.88 pts). VIA -13% vs entry is the stop's job.
- Next: Thu 12/24 closes 1pm ET, Fri closed. SBC rank goes to the W52 review. ntfy sent.

---
## 2026-12-23 — MIDDAY (12:15 ET) — no trades; 8/8 held, all stops open

- All 8 25% stops verified open (`GET /v2/orders?status=open`); no orders closed today, no slot, no refill. Satellites ~91% (floor met). Own book today -1.52% vs IWM -0.87%; daily loss cap OK.
- News (8 searches): no offering, ATM, going-concern, failed trial, guide cut or takeover surfaced. CDNA re-check: the only new items are insider/director sales reported 12/21 (~$450k each); not confirmed as the cause of the 12/22 drop, not a thesis break. Filings still unchecked (EDGAR 403).
- Tooling: sourcing `../.env` in zsh echoed two credential-like values into this session's output. **For Ben:** check lines 11–12 and consider rotating them.

---
## 2026-12-23 — MARKET_OPEN — no trades; 8/8 held, no stops fired

- No WATCHING picks, 0 open slots. 9:45 ET: all 8 satellite stops open, books balanced, floor met, weekly entries 2/5. Own book today -1.03% vs IWM -0.46% (loss cap OK). CDNA $84.00 (-2.5% vs 86.16): midday re-check still owed. No ntfy.

---
## 2026-12-23 — PREMARKET (Wednesday, Week 52 day 3) — 8 held, 0 open slots, no thesis break found; PCE/GDP 8:30 ET

- Book: 8 satellites (AMPL, APPN, ATRC, CDNA, EXPO, RCEL, SBC, VIA), 92.2% of the $2,923 slice (snapshot 11:20 UTC). No IWM, cash 7.8%. **Floor met.** Weekly entries 2/5. All 8 stops open. Books balanced.
- **CDNA −7.2% on 12/22 has no cause I could find**; ordinary volume, no offering/ruling/LCD news seen. EDGAR 403, so an offering is not ruled out from filings. Midday: re-check.
- Ranker still on 12/21 data (12/22 bar missing). SBC 68 → W52 review. 0 slots, so no picks and no VETOs owed.
- Macro: VIX 17.17 live, RTY +0.26%. Nov PCE, Q3 GDP, durables and claims at 8:30 ET. Thu closes 1pm ET; Fri closed. 11 searches. No trades. No ntfy.

---
## 2026-12-22 — MARKET_CLOSE — no trades; held all 8

- Satellites 92.1% (floor met), no IWM (target_core <= 0, no rebalance), cash 7.9%. No orders closed today; all 8 25% stops open.
- Own book -0.61% vs IWM -0.69%. Since 7/20 +2.06% vs IWM -9.09% (+11.14 pts). CDNA -7.3% today (flat vs entry); VIA -13% vs entry is the stop's job.
- Next: SBC rank 68 goes to the W52 review. Thu 12/24 closes 1pm ET; Fri 12/25 closed. For Ben: EDGAR 403 on scripted checks. ntfy sent.

---
## 2026-12-22 — MARKET_OPEN — no trades; 8/8 held, no stops fired

- No WATCHING picks and 0 open slots. 9:45 ET: no orders closed today, all 8 satellite stops open, floor met (92.2%), own book today -0.02% vs IWM -0.60%. W52 entries 2/5. No ntfy.

---
## 2026-12-22 — PREMARKET (Tuesday, Week 52 day 2) — 8 held, 0 open slots, no thesis breaks; SBC rank 68

- Book: 8 satellites (AMPL, APPN, ATRC, CDNA, EXPO, RCEL, SBC, VIA). **Floor met** (92.8% at the 12/21 close), no IWM. W52 entries 2/5. No orders planned for 9:35.
- Holdings check (8 searches + Yahoo filings index): no thesis breaks. ⚠️ EDGAR gave scripts a 403 ("Undeclared Automated Tool"). It wants a declared contact, which Rocket may not supply, so filings are unconfirmed at the source. **For Ben:** the new-buy incorporation and dilution checks need a working EDGAR route.
- `rank_screen.py` (12/21 data, 627 eligible): seven holdings rank ≤ 18; **SBC 68** (32 on 12/18, window roll). Weekly rule, so the W52 review decides. No VETOs logged: with 0 slots nothing was skipped (as on 12/15).
- Fixed the SBC BUY line in trade_log: prior settled close was $6.46 (+1.4%), not $6.39.
- Macro: VIX 17.62 live (17.00 close) → full size. RTY −0.20%, NQ −1.06%. Consumer confidence 10:00 ET today; GDP Wed 8:30. 9 searches. No trades. No ntfy.

---
## 2026-12-21 — MARKET_CLOSE — held all 8; no trades at the close

- Today: MTW → EXPO and OPRT → SBC (rank decay, filled at the open). Realized -$17.78. W52 entries 2/5.
- Book: satellites 92.8% (floor met), no IWM, cash 7.2%. All 8 25% stops verified open at the broker. Own book +0.50% vs IWM +0.29%.
- Next: VIA (-13%) is left to its stop. Thu 12/24 closes 1pm ET; Fri 12/25 closed.

## 2026-12-21 — PREMARKET (Monday, Week 52 day 1) — 2 rank-decay swaps confirmed: MTW → EXPO (#20, 3 sh), OPRT → SBC (#32, 54 sh); Thu 12/24 1pm close

- Book: 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA), ~94% of the $2,925 slice (snapshot 11:20 UTC). No IWM, cash ~6%. **Floor met.** W52 entry cap resets to 0/5. The snapshot's "own book TODAY" is Friday's print; not recorded.
- Holdings check (6 searches; MTW/OPRT exiting, so skipped): **no thesis breaks.** RCEL: board change (Foley in, Curnock Cook out, effective 1/1/27). CDNA: ASH AlloHeme data, TD Cowen Buy initiation. APPN: Barclays conference (85% of new customers on the AI tier). AMPL, ATRC: nothing new. VIA: the known CFO transition.
- `rank_screen.py` is still on **12/18 data** (613 eligible), the same ranks the W51 review used: RCEL 1, VIA 2, APPN 3, CDNA 5, AMPL 6, ATRC 17, OPRT 35, MTW 82. **EXPO 20 and SBC 32 re-checked:** `eligibility` PASS, both DE, no EDGAR filings since Friday, no S-1/S-3/424B. **EXPO's Friday close is $94.04, not the $93.00 in the review card (fixed); still 3 sh.** SBC: 18% float, ADV 301k (at the floor). **Both WATCHING for 9:35**, with ARHS #34 as the alternate. 18 VETOs logged (ranks 4–25: HC/Tech caps, SLN/LILAK/LILA non-US HQ, RSKD Israel, COTY judgment).
- Macro (`macro`): **VIX 17.71 live (17.39 close 12/18) → full size.** RTY +0.24%, ES +0.42%, NQ +0.56% live (H27, corrected). Brent 88.06. **Thu 12/24 closes at 1pm ET, Fri 12/25 closed (confirmed).** 9 searches + EDGAR JSON. No trades. No ntfy.

---
## 2026-12-19 — WEEKLY REVIEW (Week 51, Saturday) — Grade B+; satellites 93.7% avg; 2 rank-decay swaps Monday

- Book **+3.71%** vs IWM +1.35% (**+2.36 pts**). Since 10/6 +10.58 pts. Since 7/20 +10.95 pts. Floor met 5/5 sessions (avg 93.7%).
- Closed 12/14 (rank decay): CBRL −0.8% (−$2.65; it fell another 3.0% after the sale), ELF +5.4% (+$17.85; −4.5% after the sale). The rotation helped. **The trade_log logged both from quotes, not fills; corrected in the W51 entry.** Lesson W51.
- Ledger: Signal 5d w=8 t +0.82, 20d w=2 (bar not met). BUY 20d +3.43% (20) vs VETO −5.50% (17). Twins 20d at the 84th pct (chance). **No change.**
- Rank (12/18 data, 614 eligible): RCEL 1, VIA 2, APPN 3, CDNA 5, AMPL 6, ATRC 17, **OPRT 35, MTW 82 → Mon: MTW → EXPO #20 (3 sh), OPRT → SBC #32 (54 sh); alternate ARHS #34.** COTY #8: judgment VETO renewed (Goldman Sell, $3.61, strategic review due by year-end).
- VIX closed **17.39** (12/18) → full size. Short week: markets closed Fri 12/25.

---
## 2026-12-18 — PREMARKET (Friday, Week 51 day 5) — 8 held, 0 open slots, no thesis breaks; ⚠️ MTW dropped by the ranker for a 2nd day (W51 review decides); VIX closed 20.38

- Book: 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA), **94.7%** of the $2,904 slice (snapshot 11:20 UTC). No IWM, cash 5.3%. **Floor met.** Weekly entries 2/5. **Thu 12/17 close: own book +2.71% vs IWM +2.36%.** Week to date **+3.58% vs IWM +0.58% (+3.00 pts)** (snapshot).
- Holdings check (8 searches): **no thesis breaks.** Only known items (see research_log).
- `rank_screen.py` on **fresh 12/17 data** (588 eligible): RCEL 1, VIA 2, APPN 5, CDNA 6, AMPL 8, ATRC 18, OPRT 21. **MTW "NOT ELIGIBLE (volume < 300k)" again**; `eligibility` still passes it. Saturday's W51 review decides. Refill pool: COTY 12 is the first non-capped name (standing judgment VETO), then EXPO 26 and CBC 35 (unvetted). 0 slots, so no picks and no VETOs are owed.
- Macro (`macro`): **VIX closed 20.38 (12/17)**, 20.87 live → full size. **SPY +3.30%, IWM +2.47% on 12/17.** RTY −0.07%, ES −0.24%, NQ −0.52% live (H27, corrected; naive % flipped sign). Brent 86.89, gold 3,669 (−1.8%). **Today: quarterly triple witching + index rebalance** (known, so the calendar search was skipped). 8 searches. No trades. No ntfy.

---
## 2026-12-17 — PREMARKET (Thursday, Week 51 day 4) — 8 held, 0 open slots, no thesis breaks; ⚠️ MTW dropped from the ranker on volume (W51 review decides); VIX closed 23.77

- Book: 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA), ~93% of the $2,859 slice (snapshot 11:20 UTC). No IWM, cash ~7%. **Floor met.** Weekly entries 2/5. **Wed 12/16 close: own book +1.38% vs IWM +0.86%.** Week to date +1.16% vs IWM −1.72% (+2.89 pts).
- Holdings check (8 searches): **no thesis breaks.** CDNA presented AlloHeme ASH data (12/15, positive, not binary). Everything else is known items (see research_log).
- `rank_screen.py` on **fresh 12/16 data** (537 eligible): RCEL 1, VIA 2, CDNA 3, AMPL 5, APPN 7, ATRC 11, OPRT 21. **MTW is flagged "NOT ELIGIBLE (volume < 300k)" by the ranker, while `eligibility` shows a 395k average (PASS).** The two use different volume windows. Rank decay is weekly, so **Saturday's W51 review must decide MTW** (replace Monday if the ranker still excludes it). Saved `ledger/ranks/2026-12-16.csv`. 0 slots, so no picks and no VETOs are owed.
- Macro (`macro`): **VIX closed 23.77 (12/16)**, 21.96 live. SPY +1.10%, IWM +0.77% on 12/16. RTY +0.59%, ES +1.28%, NQ +1.93% live (H27, corrected). Brent 86.11. Today: housing starts/permits, claims, BoE/ECB. Fri: triple witching. 9 searches. No trades. No ntfy.

---
## 2026-12-16 — PREMARKET (Wednesday, Week 51 day 3) — 8 held, 0 open slots, no thesis breaks; retail sales/IP/flash PMIs today; VIX 24.67 live

- Book: 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA), 93.4% of the $2,821 slice (snapshot 11:20 UTC). No IWM, cash 6.6%. **Floor met.** Weekly entries 2/5. **Tue 12/15 close (snapshot): own book −0.92% vs IWM −1.66%.** Week to date −0.48% vs IWM −2.53% (+2.05 pts).
- ⚠️ **Yesterday's market_close did not run** (session limit). The fallback placed no orders. Nothing is owed: there were no fills, no stop fired, and IWM target ≤ 0 means no rebalance.
- Holdings check (8 searches): **no thesis breaks.** RCEL was added to the Russell 2000 effective 12/14. OPRT presents at Noble today. Everything else is conferences or known items (see research_log).
- `rank_screen.py` is still on **12/14 data** (the 12/15 bar was dropped as a feed gap). Every held name is ≤ 25: RCEL 1, CDNA 3, VIA 4, AMPL 6, APPN 9, ATRC 13, OPRT 21, MTW 23. Saved `ledger/ranks/2026-12-14.csv` (overwrote it, same data). 0 slots, so no picks and no VETOs are owed.
- Macro (`macro`): **VIX 24.67 live; the last close yfinance has is 24.61 (12/14), still under 25 but within 0.4.** The 12/15 VIX/SPY/IWM closes were not in the feed yet. RTY +0.22%, ES +0.56%, NQ +0.96% live (rolled to H27, corrected). Brent 82.77, gold 3,670 (−1.8%). **Today: Nov retail sales, IP and flash PMIs** (known, so the calendar search was skipped). Fri: triple witching. 8 searches. No trades. No ntfy.

---
## 2026-12-15 — MARKET_CLOSE — DID NOT RUN [automated fallback, no LLM]

The market_close routine produced no output: Claude session limit (resets 3pm (America/Denver)). It failed before doing any work: nothing was executed.
A no-LLM fallback (`scripts/degraded_close.py`) ran instead. It placed **no orders** and touched no file except this note and `portfolio_state.md`.

- **Done by the fallback:** portfolio snapshot synced, books reconciled, automated ntfy summary sent, memory commit and push attempted (the ntfy states the result).
- **NOT done today:** stop review, core rebalance, fill logging in `trade_log.md`, lessons, and tomorrow's research priorities. Broker-side stops were unaffected.
- Day (as of 13:58 MST): -1.53% (-$44) vs IWM -1.71%. Satellites 92.9% (floor 50% ✅) | Core 0.0% | Cash 7.1% of slice.
- Books vs broker: ✅ Balanced.
- Orders today: none.
- Stops armed: AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA.
- Rebalance drift, informational and NOT executed: IWM $0 vs target $0 -> in band. The core rebalance only runs at `market_close`, so it is still owed if outside the band.

---
## 2026-12-15 — midday: no trades
- 8 satellites, all 25% stops live, none fired, no refill. Own book -0.11% vs IWM -0.91%. News check inline (VIA/OPRT/APPN/MTW): no thesis break (see trade_log).

---
## 2026-12-15 — PREMARKET (Tuesday, Week 51 day 2) — 8 held, 0 open slots, no thesis breaks; PPI 8:30 today; VIX closed 24.61

- Book: 8 satellites (AMPL, APPN, ATRC, CDNA, MTW, OPRT, RCEL, VIA), ~93.5% of the $2,855 slice (snapshot 11:20 UTC). No IWM, cash ~6.5%. **Floor met.** Weekly entries 2/5. Mon 12/14 close: own book +0.71% vs IWM −0.89%. Week to date +1.50 pts.
- Holdings check (9 searches + EDGAR JSON): **no thesis breaks.** RCEL's 12/14 8-K is a board swap. OPRT's 12/08 8-K and 12/09 S-8 cover new-exec inducement RSUs, not an offering. The rest show Form 4/144 filings, conference appearances, or nothing.
- `rank_screen.py` (**12/14 data**, 567 eligible): RCEL 1, CDNA 3, VIA 4, AMPL 6, APPN 9, ATRC 13, OPRT 21, MTW 23. All ≤ 25. Saved `ledger/ranks/2026-12-14.csv`. 0 slots, so no picks and no VETOs owed. Refill pool (HC/Tech full): CBC 30 (Financial) and EXPO 34 (Industrials), both unvetted. See research_log.
- Macro (`macro`): **VIX closed 24.61 on 12/14** (23.85 live). That is under 25 (full size), but by only 0.39. Any routine placing a BUY re-reads it. RTY +0.33%, ES +0.47% live (H27, corrected). **PPI today at 8:30 ET.** Wed: retail sales/PMIs. Fri: triple witching. 10 searches. No trades. No ntfy.

---
## 2026-12-14 — PREMARKET (Monday, Week 51 day 1) — 2 rank-decay swaps confirmed: CBRL → APPN (#13), ELF → MTW (#24); retail sales + PMIs Wed

- Book: 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA), ~93% of the $2,859 slice (snapshot 11:20 UTC). No IWM, cash ~7%. **Floor met.** The W51 weekly entry cap resets to 0/5. Own-book "today" is a premarket print and is not recorded.
- Holdings check (6 searches; CBRL/ELF exiting, so skipped): no thesis breaks. CDNA: JPM conference (Jan) announced 12/10. AVITA (RCEL): nothing after the Q3 card. VIA: planned CFO transition (3/2/27). AMPL: UBS conference and one upgrade. ATRC: Piper 12/01. OPRT: Noble conference 12/16. No offering, going-concern, takeover or reverse split.
- `rank_screen.py` is still on **12/11 data** (same as the W50 review; 577 eligible): RCEL 1, CDNA 3, VIA 4, AMPL 8, ATRC 15, OPRT 23, ELF 27, CBRL 186. **APPN 13 and MTW 24 re-checked:** `eligibility` PASS. EDGAR since Saturday: APPN filed only Form 4s/144s; MTW nothing since its 10-Q on 11/04. No S-1/S-3/424B. **Both WATCHING for 9:35.** VETOs logged: XNCR 2, XERS 5, PEPG 7 (HC cap), SLN 6 (FAIL), NIQ 10, RSKD 11 (non-US incorporation), COTY 22 (judgment).
- Macro (`macro`): **VIX 23.61 live (23.25 close 12/11) → full size**; market_open re-reads it. RTY +0.35%, ES +0.28% (both rolled to the H27 contracts and corrected), NQ +0.08% live. 10-yr 4.88%. Brent 85.94 (+1.4%). **Calendar: Wed 12/16 has retail sales, industrial production and the flash PMIs; PPI is this week; Fri 12/18 is triple witching.** No FOMC/CPI. 10 searches. No trades. No ntfy.

---
## 2026-12-12 — WEEKLY REVIEW (Week 50, Saturday) — Grade C+; satellites 92.6% avg; 2 rank-decay swaps Monday

- Book **−5.40%** vs IWM −4.55% (**−0.85 pts**). Since 10/6 +8.07 pts. Since 7/20 +8.51 pts. Floor met 5/5 sessions (avg 92.6%).
- Closed (all on 12/07, rank decay): IOVA −6.2% (−$21, the exit then helped ≈ 5.4 pts), TXG +7.0% (+$24, cost ≈ 4.9 pts), APPN +8.7% (+$27, cost ≈ 2.6 pts; back at rank 13). Realized +$29. No stops fired. The rotation was a wash (exits −3.9% after sale vs buys −4.1%).
- **ATRC's rank came from a +23.9% bar on 12/04** (Edwards paused a rival device), not the Q3 card. It was bought after the spike and has faded 10%. Lesson W50 + TESTING note.
- Ledger: Signal w=7, t +0.67 (bar not met). BUY 20d +1.13% (15) vs VETO −6.17% (15); twins 20d 67th pct. **No change.**
- Rank (12/11 data, 577 eligible): RCEL 1, CDNA 3, VIA 4, AMPL 8, ATRC 15, OPRT 23, **ELF 27, CBRL 186 → Mon: CBRL → APPN #13 (6 sh), ELF → MTW #24 (14 sh).** NIQ (Ireland) and RSKD (Israel) are hard VETOs on EDGAR. COTY #22 is a judgment VETO (−17% 12/10 with no cause, strategic review due by year-end).
- VIX closed **23.25** (12/11), under 25, so full size. Re-read the VIX at the open.

---

## Session Archives

- `memory/archive/session_notes_2026-12.md` — December 2026 (12/01–12/11)
- `memory/archive/session_notes_2026-11.md` — November 2026 (11/02–11/27)
- `memory/archive/session_notes_2026-10.md` — October 2026 (through 10/31 review)
- `memory/archive/session_notes_2026-09.md` — September 2026
- `memory/archive/session_notes_2026-08.md` — August 2026
- `memory/archive/session_notes_2026-07.md` — July 2026
- `memory/archive/session_notes_2026-06.md` — June 2026
- `memory/archive/session_notes_may2026.md` — May 2026
