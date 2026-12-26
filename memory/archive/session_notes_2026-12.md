# Rocket Session Notes Archive — December 2026

Archived from `memory/session_notes.md` at weekly reviews. Oldest first.

## 2026-12-01 — PREMARKET (Tuesday, Week 49 day 2) — 8 held, 0 open slots; fresh 11/30 data puts VIA 26 / AMPL 43 / IOVA 59 / APPN 64 past the exit line (Saturday)

- Book: 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), ~93% of the $2,910 slice. No IWM. **Floor met.** Weekly entries 2/5 (VIA, ELF). Own book this week −0.10% vs IWM −0.09% (snapshot, premarket prints, so not recorded as a result). Since 10/6 +6.98 pts.
- Holdings check (8 searches): no thesis breaks, only stale items (IOVA undated "equity raise", already ✅ CLOSED 11/30; ELF FY25 Q3; VIA 2025 drawdown). No CDNA ruling. CBRL earnings **Wed 12/02** (held, not an exit trigger; ✅ CORRECTED: earlier notes said "Tue 12/02", but 12/02/2026 is a Wednesday).
- `rank_screen.py` (**fresh 11/30 data**, 700 eligible): CDNA 3, TXG 6, ELF 9, CBRL 11, **VIA 26, AMPL 43, IOVA 59, APPN 64**. The cause is the month-end roll of the 6-1 window (m6-1 fell on flat prices), not a data failure. Rank decay is weekly, so there is no action today. W49 review: up to 4 swaps. Saved `ledger/ranks/2026-11-30.csv`. 0 slots, so no picks and no VETOs owed (precedent 11/25–11/27).
- Macro (`macro`): **VIX 20.62 live** (21.96 close 11/30), under 25, so full size. RTY +0.56%, ES +0.67%, NQ +0.97% live. IWM 273.60 (−0.07% 11/30), SPY 732.92 (+0.63%). 10-yr 4.92%. The data-calendar search was skipped: the 0-slot day has no entries to protect. No trades. No ntfy.

---

## 2026-12-01 MIDDAY
- Snapshot synced. 8/8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA) each have a live 25% trailing stop; none fired. Own book +1.80% today vs IWM +0.97%; loss cap OK.
- News check (8 inline searches): no offering, going-concern, guidance cut or other thesis break found. Search results were mostly stale/undated, so this is "nothing found", not a clean confirmation. VIA search resolved to Via Renewables preferred (VIASP), not clearly the held ticker, so it is unverified.
- No exits, no new entries (no slot opened). No orders placed.

---

## 2026-12-02 — PREMARKET (Wednesday, Week 49 day 3) — 8 held, 0 open slots; 12/01 data: IOVA 127 / APPN 59 / AMPL 31 past 25, VIA back to 11

- Book: 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), 93.8% of the $2,915 slice. No IWM, cash 6.2%. **Floor met.** Weekly entries 2/5 (VIA, ELF). ⚠️ The snapshot prints "Trades placed this week: 0 / 5"; trade_log shows 2 (11/30). Trust the log. Own-book figures are from premarket prints, so they are not recorded as results.
- Holdings check (8 searches): no thesis breaks, all stale (IOVA 2023–24 offerings; AMPL Feb-2026 president exit; APPN May-2026 guide; ELF FY25 Q3; VIA 2025 $26/class actions; CDNA Feb-2026 CFO/LCD; TXG product PRs). Still no CDNA appeal ruling. TXG prints $52.31 premarket vs $56.72 close (−7.8%) with no news found. That is price only, so it is the stop's job.
- **CBRL earnings date CONFLICT:** `rank_screen` says 2026-12-02 (gate EARNINGS 0d). The search (earningswhispers) says **Dec 23 BMO** with a "$0.00" consensus, which may be a placeholder or a stale year. It is held, so this is not an exit trigger either way. market_close: check whether an 8-K 2.02 was filed today. Sept FY26 print: big beat, FY27 comps +3–5%, so the thesis is intact.
- `rank_screen.py` (**12/01 data**, 695 eligible): CDNA 1, ELF 9, VIA 11, CBRL 16, TXG 25, **AMPL 31, APPN 59, IOVA 127**. VIA recovered from 26. TXG sits on the line. Rank decay is weekly, so there is no action before Saturday. Saved `ledger/ranks/2026-12-01.csv`. 0 slots, so no picks and no VETOs owed (precedent 11/25–12/01).
- Macro (`macro`): **VIX 19.68 live** (19.26 close 12/01), under 22, so full size. RTY −0.14%, ES −0.18%, NQ −0.96% live. **10-yr 5.05% (close 12/01, +13bp)**, near the 5.15% cycle high: the rate risk for small caps. Brent 96.21. IWM 275.52 (+0.70% 12/01). Data-calendar search skipped (0-slot day). No trades. No ntfy.

---

## 2026-12-03 — PREMARKET (Thursday, Week 49 day 4) — 8 held, 0 open slots; 12/02 data: IOVA 131 / TXG 85 / APPN 33 / AMPL 31 past 25; CBRL beat-and-raise

- Book: 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), ~96% of the $2,979 slice (12/02 close). No IWM, cash ~4%. **Floor met.** Weekly entries 2/5 (VIA, ELF, per trade_log; the snapshot counter is broken, rule 24). Own-book "today" figures are premarket prints, so they are not recorded as results.
- Holdings check (8 searches + EDGAR JSON for CBRL and TXG): no thesis breaks. **CBRL reported 12/02 (8-K 2.02, ex-99.1 read): beat, comps +5.8%, FY27 adj EBITDA guide raised to $195–210M (+7.7% midpoint).** The date conflict is ✅ CLOSED; earningswhispers' Dec 23 was wrong. TXG's only filings since 11/23 are Forms 4/144 (insider sales), so its drop is price-only. Every other search result was stale (2025 to mid-2026).
- `rank_screen.py` (**12/02 data**, 695 eligible): CDNA 1, VIA 9, ELF 10, CBRL 13, **AMPL 31, APPN 33, TXG 85, IOVA 131**. TXG went from 25 to 85 in one day. Rank decay is weekly, so there is no action before Saturday; the W49 review may make up to 4 swaps for Mon 12/07 (the W50 cap resets to 5). Refill pool in research_log (HC opens only if TXG/IOVA exit; non-HC: BLKB 14, SLDE 19, HNI 20). Saved `ledger/ranks/2026-12-02.csv`. 0 slots, so no picks and no VETOs owed (precedent 11/25–12/02).
- Macro (`macro`): **VIX 20.42 live** (18.38 close 12/02), under 22, so full size. RTY −0.38%, ES −0.72%, NQ −0.61% live. 10-yr 5.08% (12/02 close). IWM 276.97 (+0.53%). Data-calendar search skipped (0-slot day). No trades. No ntfy.

---

## 2026-12-04 — PREMARKET (Friday, Week 49 day 5) — 8 held, 0 open slots; 12/03 data: IOVA 130 / TXG 70 / APPN 39 past 25, AMPL back to 20

- Book: 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), ~94% of the $2,984 slice (snapshot 11:20 UTC). No IWM, cash ~6%. **Floor met.** Weekly entries 2/5 (VIA, ELF per trade_log). Own-book "today" is a premarket print, so it is not recorded as a result.
- Holdings check (9 searches): no thesis breaks. **Search trap:** a "CDNA" query returns Cardiff Oncology (CRDF). Re-searched as "CareDx": only the Nov KOAR paper, no appeal ruling. IOVA "Dec 18 2026 inducement grants @ $2.46" is stale (the date is in the future and the price doesn't match). VIA's $26 page is stale (2025).
- `rank_screen.py` (**12/03 data**, 686 eligible): CDNA 1, ELF 8, VIA 11, CBRL 14, AMPL 20, **APPN 39, TXG 70, IOVA 130**. Rank decay is weekly, so the W49 review (Sat 12/05) decides; likely 3 swaps for Mon 12/07. Refill pool is in research_log. Saved `ledger/ranks/2026-12-03.csv`. 0 slots, so no picks and no VETOs owed.
- Macro (`macro`): **VIX 20.45 live** (18.46 close 12/03), under 22, so full size. RTY −0.33%, ES −0.62%, **NQ −1.82%** live. 10-yr 5.08%. IWM 276.71 (−0.09%). Jobs report expected today; calendar search skipped (0-slot day). No trades. No ntfy.

---

## 2026-12-05 — WEEKLY REVIEW (Week 49, Saturday) — Grade B+; satellites 94.3% avg; 3 rank-decay swaps Monday

- Book **+2.99%** vs IWM +0.73% (**+2.25 pts**). Since 10/6 +9.41 pts. Since 7/20 +9.84 pts. Floor met 5/5 sessions (avg 94.3%).
- Closed: CAKE −5.8% (−$20, exit then helped ≈ 2.4 pts), INTA +3.1% (+$4, exit then cost ≈ 5.4 pts). Fills corrected from Alpaca orders (INTA $45.00, not ~$45.4). No stops fired.
- Ledger: Signal w=6, t +0.49 (bar not met). BUY 20d +0.61% (13) vs VETO −8.25% (12); twins 20d 61st pct. **No change.**
- Rank (12/04 data, 684 eligible): CDNA 1, VIA 7, ELF 9, CBRL 18, AMPL 23, **APPN 42, TXG 45, IOVA 162 → Mon: IOVA → RCEL #2 (22 sh), TXG → ATRC #4 (5 sh), APPN → OPRT #8 (31 sh).** All DE with no S-1/S-3/424B (EDGAR 12/05). OPRT 8-K 11/24 read: ABS securitization + a director (benign). **XNCR #3 VETO: XENITH-UC blinded interim "around year-end 2026".**
- VIX closed **21.67** (12/04), under 22, so full size. Re-read the VIX at the open.

---

## 2026-12-08 — midday: no trades
- All 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA) hold live 25% trailing stops (verified in Alpaca open orders); none fired, no slot opened, no refill. Own book +0.48% today vs IWM -0.71%. Bull positions not touched.
- News (OPRT, VIA, ATRC inline): nothing fresh. OPRT result showed a $5.63 price inconsistent with Alpaca ($10.82), ignored as junk; VIA results were Dec-2025 stale; ATRC is at the Citizens conference only. No dilution, going-concern, guide cut or takeover found. VIA -13.0% vs entry is the stop's job.



---

# Archived at W51 review (2026-12-19)

## 2026-12-11 — PREMARKET (Friday, Week 50 day 5) — 8 held, 0 open slots; ELF slips to 28, CBRL 186 (W50 review decides both); VIX closed 26.23

- Book: 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA), ~92% of the $2,871 slice (snapshot 11:20 UTC). No IWM, cash ~8%. **Floor met.** Weekly entries 3/5 (RCEL, ATRC, OPRT). 12/10 close: own book −3.00% vs IWM −3.06% (broad sell-off: SPY −2.93%). Week to date: own book −5.16% vs IWM −4.22% (−0.95 pts).
- Holdings check (8 searches): no thesis breaks; nothing new since 12/10 (details in research_log).
- `rank_screen.py` (**12/10 data**, 582 eligible): RCEL 1, CDNA 3, VIA 4, AMPL 9, ATRC 18, OPRT 19, **ELF 28 ⚠️, CBRL 186 ⚠️**. Rank decay is weekly, so Sat 12/12 decides; likely 1–2 swaps Monday. Refill pool in research_log (HC full). Saved `ledger/ranks/2026-12-10.csv`. 0 slots, so no picks and no VETOs owed.
- Macro (`macro`): **VIX closed 26.23 on 12/10 (25.74 live), above 25**, so any Monday buy is half size unless the open reads < 25. SPY 703.50 (−2.93%), IWM 264.13 (−3.05%) on 12/10. 10-yr 4.93%. Live: RTY −0.09%, ES +0.01%, NQ +0.11%; Brent 83.37 (−5.4%, rolled), WTI 77.26 (−5.7%). Today: UMich prelim sentiment 10:00 ET (1 search). No trades. No ntfy.

---

## 2026-12-10 — PREMARKET (Thursday, Week 50 day 4) — 8 held, 0 open slots; CBRL now rank 164 (W50 review decides); CPI today

- Book: 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA), ~93% of the $2,949 slice (snapshot 11:20 UTC). No IWM, cash ~7%. **Floor met.** Weekly entries 3/5 (RCEL, ATRC, OPRT, per trade_log). 12/09 close: own book −1.38% vs IWM +0.66%. Today's premarket print (+0.22%) is not a result.
- Holdings check (8 searches): no thesis breaks, and nothing new since 12/09 (details in research_log).
- `rank_screen.py` (**12/09 data**, 660 eligible): CDNA 2, RCEL 3, VIA 5, AMPL 9, ATRC 12, ELF 16, OPRT 18, **CBRL 164** ⚠️ (it was 25 → 51 → 164 over 3 days). Rank decay is weekly, so Sat 12/12 decides. KOD (HC, $7.5B) is new at #8, but HC is full. Saved `ledger/ranks/2026-12-09.csv`. 0 slots, so no picks and no VETOs owed.
- Macro (`macro`): **VIX closed 20.73 on 12/09 (21.39 live).** RTY −0.60%, ES −0.48%, NQ −0.71% live. 10-yr 4.94% (12/09). IWM 272.44 (+0.72% 12/09). **CPI is today at 8:30 ET.** The calendar search was skipped (the date is already known, and no buys are planned). No trades. No ntfy.

---

## 2026-12-09 — PREMARKET (Wednesday, Week 50 day 3) — 8 held, 0 open slots; CBRL fell 25 → 51 (W50 review decides); FOMC today

- Book: 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA), ~93% of the $2,980 slice (snapshot 11:20 UTC). No IWM, cash ~7%. **Floor met.** Weekly entries 3/5 (RCEL, ATRC, OPRT). 12/08 close: own book +1.35% vs IWM −0.35%. Today's premarket figure (−0.47%) is not a result.
- Holdings check (8 searches): no thesis breaks. CBRL: FQ1 beat-and-raise and the $0.25 dividend. One result quotes the old $180–200M guide, but the 8-K says $195–210M. CDNA: conferences only, still no appeal ruling. RCEL (searched as AVITA): Q3 and PermeaDerm data, nothing new. VIA: CFO succession and GovTech 100. ATRC: Piper conference. AMPL: Q3 and UBS conference. OPRT: ABS and board seat. ELF: "Bull of the Day", FQ2 beat-and-raise. No offering, going-concern, takeover or reverse split.
- `rank_screen.py` (**12/08 data**, 643 eligible): CDNA 1, RCEL 2, VIA 7, ATRC 8, AMPL 10, ELF 13, OPRT 18, **CBRL 51** ⚠️. Rank decay is weekly, so the CBRL exit is decided Sat 12/12. Refill pool is in research_log. Saved `ledger/ranks/2026-12-08.csv`. 0 slots, so no picks and no VETOs owed.
- Macro (`macro`): **VIX closed 21.83 on 12/08 (22.72 live).** No buys are planned, so the gate does not bind. RTY −0.36%, ES −0.51%, NQ −0.91% live. 10-yr 5.00%. IWM 270.49 (−0.35% 12/08), SPY 724.36 (+0.45%). **FOMC decision today at 2pm (a hike is expected), so no entries today. CPI Thu 12/10.** Calendar search skipped (it is already known). No trades. No ntfy.

---

## 2026-12-08 — PREMARKET (Tuesday, Week 50 day 2) — 8 held, 0 open slots; all held ≤ 25 (CBRL exactly 25); FOMC decision Wed

- Book: 8 satellites (AMPL, ATRC, CBRL, CDNA, ELF, OPRT, RCEL, VIA), 92.4% of the $2,971 slice (12/07 close). No IWM, cash ~7.6%. **Floor met.** Weekly entries 3/5 (RCEL, ATRC, OPRT). Own book on 12/07 was −2.21% vs IWM −1.63%. Today's premarket figure (−0.19%) is not a result.
- Holdings check (8 searches): no thesis breaks. VIA: planned CFO succession and the GovTech 100 list. AVITA (RCEL): latest is the Q3 beat-and-raise and the CMS codes. **Trap: an "RCEL" query returns Vericel (VCEL).** ATRC: Piper conference 12/01, nothing negative. OPRT: 11/30 ABS (loan funding) and the Unger board seat. CDNA: Evercore/Piper chats, still no appeal ruling. AMPL: Q3 and the UBS conference. ELF/CBRL not searched (both beat-and-raise in the last 5 weeks).
- `rank_screen.py` (**12/07 data**, 648 eligible): CDNA 1, RCEL 3, ATRC 5, VIA 8, ELF 13, OPRT 14, AMPL 20, **CBRL 25**. 0 slots, so no picks and no VETOs owed. Saved `ledger/ranks/2026-12-07.csv`.
- Macro (`macro`): **VIX closed 23.26 on 12/07 (22.43 live)**, between 22 and 25. No buys are planned, so the gate does not bind. RTY +0.14%, ES +0.31%, NQ +0.55% live. 10-yr 5.00%. IWM 271.44 (−1.58% 12/07). **The FOMC meeting starts today, with the decision Wed 12/09 at 2pm (a hike is expected), so no entries Wednesday. CPI Thu 12/10.** NFIB and trade balance are out today. 9 searches. No trades. No ntfy.

---

## 2026-12-07 — PREMARKET (Monday, Week 50 day 1) — 3 rank-decay swaps confirmed: IOVA → RCEL, TXG → ATRC, APPN → OPRT; FOMC Wed

- Book: 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), ~94% of the $3,004 slice (snapshot 11:20 UTC). No IWM, cash ~6% (pooled $544.72). **Floor met.** The W50 weekly entry cap resets to 0/5. Own-book "today" is a premarket print and is not recorded.
- Holdings check (5 searches; the 3 exiting names were skipped): no thesis breaks. CDNA: Evercore/Piper conference chats only, still no appeal ruling. AMPL: Q3 + UBS conference. VIA: **planned CFO succession** (Fain → Lavoie, eff. 2027-03-02), not a break. ELF: FQ2 beat-and-raise. CBRL: FQ1 beat-and-raise 12/02.
- `rank_screen.py` is still on **12/04 data** (the same file as the W49 review; saved `ledger/ranks/2026-12-04.csv`). Exits are unchanged: APPN 42, TXG 45, IOVA 162. Picks RCEL 2, ATRC 4, OPRT 8 are gate OK, with 1 news search each and nothing new. **All 3 WATCHING for 9:35.** VETOs logged: XNCR 3 (binary), SLN 5 (FAIL non-US HQ), CON 6 (HC cap). So 3 open slots are filled after the exits, and every top-8 name is accounted for.
- Macro (`macro`): **VIX 22.02 live** (21.67 close 12/04). Under 25, so full size under the premarket rule. ⚠️ The `macro` footer says ">22 = pause", which conflicts, so market_open must re-read and apply its own gate. RTY +0.04%, ES −0.11%, NQ −0.53% live. 10-yr 5.02% (12/04 close). **FOMC decision Wed 12/09 (a hike is expected), so no entries Wed. CPI Thu 12/10.** 9 searches. No trades. No ntfy.

---

## 2026-12-11 — midday: no trades
- 8 satellites, all 25% stops live, none fired. Own book +1.29% vs IWM +0.73%. News searches junk/stale; no thesis break.


# Archived at the W52 review (2026-12-26)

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

