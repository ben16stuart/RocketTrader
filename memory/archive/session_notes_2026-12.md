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

