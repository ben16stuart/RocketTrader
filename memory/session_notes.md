# Session Notes

Running log of recent sessions. Keep the last 3–5 entries here.
Archive entries older than 7 days to `memory/archive/session_notes_YYYY-MM.md` during weekly_review.

## 2026-12-04 — PREMARKET (Friday, Week 49 day 5) — 8 held, 0 open slots; 12/03 data: IOVA 130 / TXG 70 / APPN 39 past 25, AMPL back to 20

- Book: 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), ~94% of the $2,984 slice (snapshot 11:20 UTC). No IWM, cash ~6%. **Floor met.** Weekly entries 2/5 (VIA, ELF per trade_log). Own-book "today" is a premarket print, so it is not recorded as a result.
- Holdings check (9 searches): no thesis breaks. **Search trap:** a "CDNA" query returns Cardiff Oncology (CRDF). Re-searched as "CareDx": only the Nov KOAR paper, no appeal ruling. IOVA "Dec 18 2026 inducement grants @ $2.46" is stale (the date is in the future and the price doesn't match). VIA's $26 page is stale (2025).
- `rank_screen.py` (**12/03 data**, 686 eligible): CDNA 1, ELF 8, VIA 11, CBRL 14, AMPL 20, **APPN 39, TXG 70, IOVA 130**. Rank decay is weekly, so the W49 review (Sat 12/05) decides; likely 3 swaps for Mon 12/07. Refill pool is in research_log. Saved `ledger/ranks/2026-12-03.csv`. 0 slots, so no picks and no VETOs owed.
- Macro (`macro`): **VIX 20.45 live** (18.46 close 12/03), under 22, so full size. RTY −0.33%, ES −0.62%, **NQ −1.82%** live. 10-yr 5.08%. IWM 276.71 (−0.09%). Jobs report expected today; calendar search skipped (0-slot day). No trades. No ntfy.

---

## 2026-12-03 — PREMARKET (Thursday, Week 49 day 4) — 8 held, 0 open slots; 12/02 data: IOVA 131 / TXG 85 / APPN 33 / AMPL 31 past 25; CBRL beat-and-raise

- Book: 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), ~96% of the $2,979 slice (12/02 close). No IWM, cash ~4%. **Floor met.** Weekly entries 2/5 (VIA, ELF, per trade_log; the snapshot counter is broken, rule 24). Own-book "today" figures are premarket prints, so they are not recorded as results.
- Holdings check (8 searches + EDGAR JSON for CBRL and TXG): no thesis breaks. **CBRL reported 12/02 (8-K 2.02, ex-99.1 read): beat, comps +5.8%, FY27 adj EBITDA guide raised to $195–210M (+7.7% midpoint).** The date conflict is ✅ CLOSED; earningswhispers' Dec 23 was wrong. TXG's only filings since 11/23 are Forms 4/144 (insider sales), so its drop is price-only. Every other search result was stale (2025 to mid-2026).
- `rank_screen.py` (**12/02 data**, 695 eligible): CDNA 1, VIA 9, ELF 10, CBRL 13, **AMPL 31, APPN 33, TXG 85, IOVA 131**. TXG went from 25 to 85 in one day. Rank decay is weekly, so there is no action before Saturday; the W49 review may make up to 4 swaps for Mon 12/07 (the W50 cap resets to 5). Refill pool in research_log (HC opens only if TXG/IOVA exit; non-HC: BLKB 14, SLDE 19, HNI 20). Saved `ledger/ranks/2026-12-02.csv`. 0 slots, so no picks and no VETOs owed (precedent 11/25–12/02).
- Macro (`macro`): **VIX 20.42 live** (18.38 close 12/02), under 22, so full size. RTY −0.38%, ES −0.72%, NQ −0.61% live. 10-yr 5.08% (12/02 close). IWM 276.97 (+0.53%). Data-calendar search skipped (0-slot day). No trades. No ntfy.

---

## 2026-12-02 — PREMARKET (Wednesday, Week 49 day 3) — 8 held, 0 open slots; 12/01 data: IOVA 127 / APPN 59 / AMPL 31 past 25, VIA back to 11

- Book: 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), 93.8% of the $2,915 slice. No IWM, cash 6.2%. **Floor met.** Weekly entries 2/5 (VIA, ELF). ⚠️ The snapshot prints "Trades placed this week: 0 / 5"; trade_log shows 2 (11/30). Trust the log. Own-book figures are from premarket prints, so they are not recorded as results.
- Holdings check (8 searches): no thesis breaks, all stale (IOVA 2023–24 offerings; AMPL Feb-2026 president exit; APPN May-2026 guide; ELF FY25 Q3; VIA 2025 $26/class actions; CDNA Feb-2026 CFO/LCD; TXG product PRs). Still no CDNA appeal ruling. TXG prints $52.31 premarket vs $56.72 close (−7.8%) with no news found. That is price only, so it is the stop's job.
- **CBRL earnings date CONFLICT:** `rank_screen` says 2026-12-02 (gate EARNINGS 0d). The search (earningswhispers) says **Dec 23 BMO** with a "$0.00" consensus, which may be a placeholder or a stale year. It is held, so this is not an exit trigger either way. market_close: check whether an 8-K 2.02 was filed today. Sept FY26 print: big beat, FY27 comps +3–5%, so the thesis is intact.
- `rank_screen.py` (**12/01 data**, 695 eligible): CDNA 1, ELF 9, VIA 11, CBRL 16, TXG 25, **AMPL 31, APPN 59, IOVA 127**. VIA recovered from 26. TXG sits on the line. Rank decay is weekly, so there is no action before Saturday. Saved `ledger/ranks/2026-12-01.csv`. 0 slots, so no picks and no VETOs owed (precedent 11/25–12/01).
- Macro (`macro`): **VIX 19.68 live** (19.26 close 12/01), under 22, so full size. RTY −0.14%, ES −0.18%, NQ −0.96% live. **10-yr 5.05% (close 12/01, +13bp)**, near the 5.15% cycle high: the rate risk for small caps. Brent 96.21. IWM 275.52 (+0.70% 12/01). Data-calendar search skipped (0-slot day). No trades. No ntfy.

---

## 2026-12-01 — PREMARKET (Tuesday, Week 49 day 2) — 8 held, 0 open slots; fresh 11/30 data puts VIA 26 / AMPL 43 / IOVA 59 / APPN 64 past the exit line (Saturday)

- Book: 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA), ~93% of the $2,910 slice. No IWM. **Floor met.** Weekly entries 2/5 (VIA, ELF). Own book this week −0.10% vs IWM −0.09% (snapshot, premarket prints, so not recorded as a result). Since 10/6 +6.98 pts.
- Holdings check (8 searches): no thesis breaks, only stale items (IOVA undated "equity raise", already ✅ CLOSED 11/30; ELF FY25 Q3; VIA 2025 drawdown). No CDNA ruling. CBRL earnings **Wed 12/02** (held, not an exit trigger; ✅ CORRECTED: earlier notes said "Tue 12/02", but 12/02/2026 is a Wednesday).
- `rank_screen.py` (**fresh 11/30 data**, 700 eligible): CDNA 3, TXG 6, ELF 9, CBRL 11, **VIA 26, AMPL 43, IOVA 59, APPN 64**. The cause is the month-end roll of the 6-1 window (m6-1 fell on flat prices), not a data failure. Rank decay is weekly, so there is no action today. W49 review: up to 4 swaps. Saved `ledger/ranks/2026-11-30.csv`. 0 slots, so no picks and no VETOs owed (precedent 11/25–11/27).
- Macro (`macro`): **VIX 20.62 live** (21.96 close 11/30), under 25, so full size. RTY +0.56%, ES +0.67%, NQ +0.97% live. IWM 273.60 (−0.07% 11/30), SPY 732.92 (+0.63%). 10-yr 4.92%. The data-calendar search was skipped: the 0-slot day has no entries to protect. No trades. No ntfy.

---

## 2026-11-30 — PREMARKET (Monday, Week 49 day 1) — 8 held, 2 slots opening (CAKE, INTA rank decay) → VIA #10 + ELF #14 confirmed, full size

- Book: 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG), ~87% of the $2,905 slice. IWM 0.33 sh. **Floor met.** Weekly entries 0/5. Own book "today" +0.91% vs IWM +0.47% is from **premarket prints**, so it is not recorded as a result.
- Holdings check (6 searches; CAKE and INTA exit today): no thesis breaks. IOVA's "equity raise plan, −14.9%" result is undated. EDGAR (11/30) shows **no S-3/424B** since 10/15 (only 8-Ks on 10/29 and 11/05, a 10-Q, a 13G and Form 4s), so it is ✅ CLOSED as a stale item. The CBRL results are the **Dec 2025** FQ1 print; its earnings are **Tue 12/02**. CDNA has no appeal ruling. TXG, AMPL and APPN returned only stale items.
- `rank_screen.py` (**11/27 data** again, 715 eligible): CDNA 2, TXG 5, IOVA 6, CBRL 13, APPN 15, AMPL 18, CAKE 38, INTA 77. That matches the W48 review exactly. **market_open: sell CAKE 3 + INTA 3 → buy VIA 7 + ELF 3** (see research_log W49 for the order and the re-check). Both are DE with no dilution filings (EDGAR JSON 11/30). The bearish news results are stale (VIA's post-IPO 2025 drop; ELF's FY25 Q3 Feb 2025 print).
- VETOs logged: RCEL 1, ATRC 3, XNCR 7 (HC cap); ECO 4, SLN 8 (FAIL non-US HQ).
- Macro (`macro`): **VIX 23.44 live**, under 25, so full size. RTY +0.43%, ES +0.52%, NQ +1.05% live. No major data today; ISM Manufacturing is likely Tue 12/01 and the jobs report Fri 12/04 (calendar unconfirmed). No trades. No ntfy.
- Reconciliation is ✅ balanced, and **STT is no longer in the account** (snapshot 11/30). The "STT UNATTRIBUTED" carry-forward line is ✅ CLOSED (rule 39).

---

## 2026-11-28 — WEEKLY REVIEW (Week 48, Saturday) — Grade B−; satellites 86.5% avg; 2 rank-decay swaps Monday

- Book **+6.60%** vs IWM +6.69% (**−0.10 pts**, ≈ +$180). Since 10/6 +7.00 pts. Since 7/20 +7.50 pts. Floor met 4/4 sessions (avg 86.5%; Thu closed).
- 1 closed trade: PAYS +7.7% (+$27, +0.31R, rank decay). It then ran to $11.15 (+10.4% after the exit vs IWM ≈ +3%), so this exit cost money. No stops fired.
- Ledger: Signal is unchanged from W47 (w=5, t +0.49). BUY 20d +1.94% (9 names) vs VETO −6.97% (10); twins 20d 70th pct. EXIT 10d −8.12% (6). Nothing at its bar. **No change.**
- Rank (11/27 data, 716 eligible): CDNA 2, TXG 5, IOVA 6, CBRL 13 (earnings 12/02), APPN 15, AMPL 18, **CAKE 38, INTA 77 → replace Mon: CAKE → ELF #14, INTA → VIA #10.** Both are DE with no S-1/S-3/424B since 10/25. The ELF 8-K 5.02 (11/16) is read: the CAO was named principal accounting officer and the CFO stays. Benign, CLOSED. **NIQ #12 is Irish plc, a hard VETO.**
- VIX closed **23.81** (11/27), under 25, so full size: ELF 3 sh, VIA 7 sh. Re-read the VIX at the open.

---

## 2026-11-27 — PREMARKET (Friday, half day, 1:00 PM ET close) — 8 held, 0 open slots; ranking unchanged (11/25 data), CAKE 30

- Book: 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG), ~86% of the $2,881 slice. IWM 0.33 sh (~3%). **Floor met.** Weekly entries 1/5. Snapshot "this week" +6.15% vs IWM +6.34% is from **live premarket prints, not closes**, so it isn't recorded as a result.
- Holdings check (8 searches + 2 dating checks): no thesis breaks. The AMPL president departure is the **Feb 2026** 8-K. The IOVA $350M offering is a **2025** item. No CDNA appeal ruling.
- `rank_screen.py` (still **11/25 data**, 672 eligible): CDNA 1, TXG 5, AMPL 6, IOVA 9, APPN 16, CBRL 23 (earnings 12/02), INTA 24, **CAKE 30**. The W48 review decides CAKE, and maybe INTA. Unheld top 8: RCEL 2, ATRC 3, XNCR 8 (HC cap), UTZ 4 (pin), SLN 7 (FAIL). 0 slots, so no picks and no VETOs owed. The emergency refill is ELF #25 (unchecked).
- Macro (`macro`): **VIX 24.93 live** (26.80 prior), under 25 for the first time since 11/16, so full size if it holds. RTY +1.49%, ES +1.79%, NQ +2.45% vs the 11/25 closes (live). Gold +3.9% (roll-corrected), Brent +1.5% (roll sign flip corrected). Closes: IWM 268.87 / SPY 716.70 (11/25). The data-calendar search was skipped: Thursday's premarket already established that Friday is a 1:00 PM close with no major data. No trades. No ntfy.
- Still unresolved: STT UNATTRIBUTED (Bull's). Not touched.

---

## 2026-11-26 — PREMARKET (Thursday, THANKSGIVING — market closed; prepared for Fri 11/27 half day) — 8 held, 0 open slots; CAKE rank 30 (3rd day > 25)

- Book: 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG), ~86% of the $2,859 slice. IWM 0.33 sh (~3%). **Floor met.** Weekly entries 1/5. Own book this week +5.12% vs IWM +4.78% (+0.34 pts). Since 10/6: +7.30 pts. Since 7/20: +7.78 pts.
- Holdings check (8 searches): no thesis breaks. The INTA "CFO sale 11/24" is the 2025 item again. IOVA's lung-data drop is from 10/29. No ruling on the CDNA appeal.
- `rank_screen.py` (11/25 data, 673 eligible): CDNA 1, TXG 5, AMPL 6, IOVA 9, APPN 16, CBRL 23, INTA 24, **CAKE 30**. **W48 review: CAKE is the prime replacement.** CBRL recovered under 25, and INTA sits at the edge. Unheld top 8: RCEL 2, ATRC 3, XNCR 8 (HC cap), UTZ 4 (pin), SLN 7 (FAIL). 0 slots, so no picks and no VETOs owed. The top 20 has no clean refill. Saved `ledger/ranks/2026-11-25.csv`.
- Macro: **VIX 27.36 live** (28.29 close 11/25), in the 25–30 band, so any refill is half size. RTY +0.28%, ES +0.41%, NQ +0.27% live (holiday Globex). IWM 268.87 (+0.65% 11/25), SPY 716.70 (−0.29%). 10-yr 4.85%. Fri 11/27: 1:00 PM ET close, thin tape, no major data. No trades. No ntfy.
- Still unresolved: STT UNATTRIBUTED (Bull's). Not touched.

---

## 2026-11-25 — PREMARKET (Wednesday, Week 48 day 3) — 8 held, 0 open slots; CBRL 27 + CAKE 31 both past the exit line (Saturday)

- Book: 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG), 86.0% of the $2,854 slice. IWM 0.33 sh (3.1%). **Floor met.** Weekly entries 1/5. Own book this week +4.65% vs IWM +3.14% (+1.52 pts; from premarket prints). Since 10/6: +8.34 pts.
- Holdings check (8 searches): no thesis breaks, only Q3 recaps. The INTA "CFO sale 11/24" is the 2025 item again. No ruling on the CDNA appeal.
- `rank_screen.py` (11/24 data, 648 eligible): CDNA 1, TXG 5, INTA 6, AMPL 8, APPN 11, IOVA 17, **CBRL 27, CAKE 31**. Rank decay is weekly, so there is no action before the W48 review. Unheld top 8: RCEL 2, ATRC 3 (HC cap), UTZ 4 (pin), SLN 7 (FAIL). 0 slots, so no picks and no VETOs owed. The top 20 has no clean refill (HC and Tech at cap). See research_log. Saved `ledger/ranks/2026-11-24.csv`.
- Macro: **VIX 29.23 live** (26.36 close 11/24), in the 25–30 band, so any refill is half size. RTY −0.93%, ES −1.51%, NQ −2.42% live. IWM 267.14 (+0.53% 11/24). 10-yr 4.90%. 8:30 ET: GDP 2nd estimate, Oct PCE, claims. New home sales at 10:00. Thanksgiving Thursday, Friday half day. No trades. No ntfy.
- Still unresolved: STT UNATTRIBUTED (Bull's). Not touched.

---

## 2026-11-24 — PREMARKET (Tuesday, Week 48 day 2) — 8 held, 0 open slots; CAKE rank 33 (watch for Saturday)

- Book: 8 satellites (AMPL, APPN, CAKE, CBRL, CDNA, INTA, IOVA, TXG), ~87% of the $2,823 slice. IWM ≈ 0.33 sh. **Floor met.** Weekly entries 1/5 (INTA). Own book this week +4.22% vs IWM +2.93% (+1.29 pts). Since 10/6: +8.11 pts.
- Holdings check (8 searches): no thesis breaks, only Q3 recaps and stale items. The INTA "CFO sale 11/24" is a 2025 item.
- `rank_screen.py` (11/23 data, 620 eligible): CDNA 1, TXG 4, AMPL 6, INTA 7, IOVA 9, APPN 10, CBRL 21, **CAKE 33**. That is over 25, but rank decay is weekly, so there is no action before the W48 review. Unheld top 8: RCEL 2, UTZ 3, SLN 5 (FAIL), VIA 8. 0 slots, so no picks and no VETOs owed. Saved `ledger/ranks/2026-11-23.csv`.
- Macro: **VIX 28.58 live** (26.62 close 11/23), in the 25–30 band, so any refill is half size. RTY −0.43%, NQ −1.79% live. IWM 265.74 (+3.56% 11/23). 10-yr 4.92%. Conference Board consumer confidence 10:00 ET. Thanksgiving Thursday (closed), Friday half day. No trades. No ntfy.
- Still unresolved: STT UNATTRIBUTED (Bull's). Not touched.

---

## Session Archives

- `memory/archive/session_notes_2026-11.md` — November 2026 (11/02–11/13)
- `memory/archive/session_notes_2026-10.md` — October 2026 (through 10/31 review)
- `memory/archive/session_notes_2026-09.md` — September 2026
- `memory/archive/session_notes_2026-08.md` — August 2026
- `memory/archive/session_notes_2026-07.md` — July 2026
- `memory/archive/session_notes_2026-06.md` — June 2026
- `memory/archive/session_notes_may2026.md` — May 2026

---

## 2026-11-30 — midday
- 8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA) all have live 25% trailing stops; none fired. Satellite floor met (92.2%). Book -0.98% today vs IWM -0.01%.
- News check on all 8: search returned only stale/undated items (prices quoted didn't match live), no dated thesis break. IOVA hit mentions an "equity raise plan"/governance drop but price cited ($5.00) is far below live $7.06, so it is old. No action. Worth a filings look at the close if IOVA weakens further (-8.3% from entry).
- No slot opened, no trades, no ntfy.

## 2026-12-01 MIDDAY
- Snapshot synced. 8/8 satellites (AMPL, APPN, CBRL, CDNA, ELF, IOVA, TXG, VIA) each have a live 25% trailing stop; none fired. Own book +1.80% today vs IWM +0.97%; loss cap OK.
- News check (8 inline searches): no offering, going-concern, guidance cut or other thesis break found. Search results were mostly stale/undated, so this is "nothing found", not a clean confirmation. VIA search resolved to Via Renewables preferred (VIASP), not clearly the held ticker, so it is unverified.
- No exits, no new entries (no slot opened). No orders placed.
