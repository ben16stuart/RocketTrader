"""
Sync live Alpaca account state into memory/portfolio_state.md.
Run at the start of every routine session.
Usage: python scripts/portfolio_snapshot.py
"""
import os
import sys
from datetime import datetime, timezone

# Allow running from project root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts.alpaca_client import get_account, get_positions, get_open_orders, is_market_open, AGENT_EQUITY_PCT

MEMORY_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "memory", "portfolio_state.md"
)

# Original standalone-account inception (kept for historical reference in weekly_reviews/).
ORIGINAL_INCEPTION_DATE = "2026-04-20"

# Bull and Rocket merged onto one shared Alpaca account on this date. From here forward,
# "return since inception" tracks Rocket's AGENT_EQUITY_PCT slice of the shared account,
# rebased at the moment of the merge — not the original standalone $100k baseline, which
# no longer applies once the account is shared. Prior performance is preserved in
# memory/weekly_reviews/ and is not erased, just no longer the live tracking baseline.
REBASE_DATE = "2026-07-20"
REBASE_ALLOCATED_VALUE = 3_031.73  # Rocket's 30% slice of $10,105.77 shared value at rebase


def get_benchmark_return_since_inception() -> float:
    try:
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        from scripts.market_data import get_benchmark_return
        return get_benchmark_return(REBASE_DATE)
    except Exception:
        return 0.0


def count_weekly_trades(trade_log_path: str) -> int:
    """New satellite positions opened this calendar week, from trade_log.md BUY headers.

    Rewritten 2026-12-02. The old parser required three "—"-separated header parts, which
    matches Bull's "## date — SYM — BUY" but never Rocket's "## date — SYM BUY", so Rocket's
    weekly-cap count read 0 while it had bought 2 (VIA, ELF on 11/30). It also counted core
    (SPY/IWM) rebalances, which are exempt from the weekly cap.
    """
    import re
    from datetime import date, timedelta
    hdr = re.compile(r"^## (\d{4}-\d{2}-\d{2}) — (.*)$")
    week_start = date.today() - timedelta(days=date.today().weekday())
    count = 0
    try:
        with open(trade_log_path) as f:
            for line in f:
                m = hdr.match(line.strip())
                if not m:
                    continue
                try:
                    d = date.fromisoformat(m.group(1))
                except ValueError:
                    continue
                rest = m.group(2)
                if d >= week_start and re.search(r"\bBUY\b", rest) and not re.search(r"\b(CORE|SPY|IWM)\b", rest):
                    count += 1
        return count
    except Exception:
        return 0


def own_book_rows(agent, bench):
    """Rows for this agent's OWN performance (agent_performance.py), or [] if unavailable.

    Added 2026-10-13. The 'return since rebase' rows below are the SHARED account's
    return (each slice is a fixed % of the whole account), identical for Bull and
    Rocket, so they say nothing about either agent's own picks.
    """
    try:
        from scripts.agent_performance import compute, split_text, REBUILD, RESET
        r = compute()
    except Exception as exc:
        return [f"| ⚠️ Own-book performance unavailable | {str(exc)[:60]} |"]
    rows = []
    # Daily loss cap on the agent's OWN book (2026-11-11). Sessions used to judge the 5% cap
    # against the shared account: on 11/5 Bull's own book lost $431 against a $352 cap and
    # it went unnoticed because the shared account was only -2.5%.
    t = r.get("today")
    if t and r.get("live") is not None:
        try:
            from scripts.alpaca_client import get_account, AGENT_EQUITY_PCT
            cap = 0.05 * float(get_account()["portfolio_value"]) * AGENT_EQUITY_PCT
            hit = t["pnl"] <= -cap
            rows.append(f"| **{agent} own book TODAY** | **{'+' if t['pnl'] >= 0 else '-'}${abs(t['pnl']):,.0f} ({100 * t['ret']:+.2f}%)** vs {bench} "
                        f"{100 * t['bench']:+.2f}% · daily loss cap ${cap:,.0f}: "
                        + ("🚨 **HIT — no new positions today (never liquidate)**" if hit else "OK") + " |")
        except Exception:
            pass
    # Each gap is split into market exposure vs stock picks (2026-12-20): a low-beta book
    # "beats" a falling benchmark without any skill. Grade on picks, never the raw gap.
    periods = [("since_rebase", "since 7/20"), ("since_reset", "since 10/6 (new rules)")]
    if REBUILD != RESET:
        periods.append(("since_rebuild", f"since {REBUILD:%-m/%-d} (rank→judge)"))
    periods.append(("week", "this week"))
    for k, lab in periods:
        v = r.get(k)
        if v:
            split = split_text(v, short=True)
            rows.append(f"| **{agent} own book {lab}** | **{100 * v['ret']:+.2f}%** vs {bench} "
                        f"{100 * v['bench']:+.2f}% → **{100 * (v['ret'] - v['bench']):+.2f} pts**"
                        + (f" = {split}" if split else "") + " |")
    return rows

def build_snapshot() -> str:
    account   = get_account()
    positions = get_positions()
    orders    = get_open_orders()

    shared_account_value = float(account["portfolio_value"])
    cash                 = float(account["cash"])
    unrealized_pl        = float(account.get("unrealized_pl", 0))

    allocated_equity = shared_account_value * AGENT_EQUITY_PCT
    invested         = shared_account_value - cash

    rocket_return    = (allocated_equity - REBASE_ALLOCATED_VALUE) / REBASE_ALLOCATED_VALUE * 100
    benchmark_return = get_benchmark_return_since_inception()
    vs_benchmark     = rocket_return - benchmark_return

    # Satellite-floor visibility. CLAUDE.md "Hard Guardrails" (2026-09-17) requires
    # satellites (actively-picked stocks) to be >=50% of Rocket's slice at all times,
    # with the unfilled remainder parked in IWM (the old <=50% IWM cap was lifted
    # 2026-10-06 -- it only produced idle cash). The breach is still flagged here and
    # escalated by the routines, so it cannot hide. Computed here,
    # not just in market_close's rebalance math, so the split is visible every
    # session and can't go unnoticed the way a multi-week satellite drought did.
    satellite_value = core_value = 0.0
    try:
        from scripts.position_reconciler import reconcile as _reconcile
        _repo_for_pct = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        _rec_for_pct = _reconcile(positions, _repo_for_pct, "Rocket", "Bull")
        _by_sym = {p["symbol"]: float(p["market_value"]) for p in positions}
        satellite_value = sum(_by_sym.get(s, 0.0) for s in _rec_for_pct.get("matched", []))
        core_value      = sum(_by_sym.get(s, 0.0) for s in _rec_for_pct.get("core", []))
    except Exception:
        pass
    satellite_pct = (satellite_value / allocated_equity * 100) if allocated_equity else 0.0
    core_pct      = (core_value / allocated_equity * 100) if allocated_equity else 0.0
    floor_ok      = satellite_pct >= 50.0

    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    trade_log_path = os.path.join(os.path.dirname(MEMORY_FILE), "trade_log.md")
    weekly_trades  = count_weekly_trades(trade_log_path)

    lines = [
        f"# Portfolio State",
        f"",
        f"**Last Updated**: {now_str}",
        f"**Account**: Alpaca Paper Trading — SHARED with Bull (merged {REBASE_DATE})",
        f"",
        f"---",
        f"",
        f"## Account Summary",
        f"",
        f"| Metric | Value |",
        f"|--------|-------|",
        f"| Shared Account Value (Bull + Rocket) | ${shared_account_value:,.2f} |",
        f"| Rocket's Allocated Slice ({AGENT_EQUITY_PCT:.0%}) | ${allocated_equity:,.2f} |",
        f"| Cash Available (shared, pooled) | ${cash:,.2f} |",
        f"| Total Invested (both agents) | ${invested:,.2f} |",
        f"| Unrealized P&L (shared) | ${unrealized_pl:+,.2f} |",
        *own_book_rows("Rocket", "IWM"),
        f"| Rocket return since rebase (SHARED account, not own book) | {rocket_return:+.2f}% |",
        f"| IWM return since rebase | {benchmark_return:+.2f}% |",
        f"| Shared account vs IWM (not Rocket's own — use the bold rows) | {vs_benchmark:+.2f}% |",
        f"",
        f"### Deployment — Satellite Floor",
        f"",
        f"| Sleeve | % of slice | Rule |",
        f"|--------|-----------|------|",
        f"| **Satellites (stock picks)** | {satellite_pct:.1f}% | must be >= 50.0% |",
        f"| Core (IWM) | {core_pct:.1f}% | absorbs the leftover (no cap since 2026-10-06) |",
        f"| Cash | {max(0.0, 100.0 - satellite_pct - core_pct):.1f}% | buffer only (<= 10%) |",
        f"",
        (f"✅ **Satellite floor met.**" if floor_ok else
         f"🚨 **SATELLITE FLOOR BREACHED — {satellite_pct:.1f}% < 50%.** Rocket is not "
         f"deployed in enough stock picks (the shortfall sits in IWM, not cash). This is "
         f"not a market call to sit out. Fill open slots from `python scripts/rank_screen.py` "
         f"(max 5 new per week); every skipped top-8 name must be a logged VETO."),
        f"",
        f"**Rebase Date**: {REBASE_DATE} (account merged with Bull — prior standalone",
        f"history since {ORIGINAL_INCEPTION_DATE} is preserved in memory/weekly_reviews/)",
        f"",
        f"⚠️ **Cash and buying power above are POOLED with Bull.** Before sizing any",
        f"trade, check actual available cash — do not assume the full allocated slice",
        f"is available if Bull has open positions consuming shared cash.",
        f"",
        f"---",
        f"",
        f"## Open Positions (shared account — yours AND Bull's)",
        f"",
        f"Ownership is reconciled below — do not re-derive it from the trade log.",
        f"",
    ]

    if positions:
        # Alpaca's `current_price` is the last TRADE, which outside regular hours is a
        # thin pre/post-market print — while `avg_entry_price` in the same row is a
        # settled fill. Printing them side by side with no session label puts two
        # different dates in one row. Emit the session state and carry the settled
        # prior close alongside. (Fix mirrored from OpusTrader 2026-09-02.)
        _open = is_market_open()
        _price_hdr = "Price (LIVE, session open)" if _open else "Price (⚠️ NOT a settled close)"
        lines += [
            f"| Symbol | Shares | Entry Price | {_price_hdr} | Prior Settled Close | Unrealized P&L | P&L % |",
            f"|--------|--------|-------------|---------------|---------------------|----------------|-------|",
        ]
        for p in positions:
            sym    = p["symbol"]
            qty    = float(p["qty"])
            entry  = float(p["avg_entry_price"])
            curr   = float(p["current_price"])
            prior  = p.get("lastday_price")
            prior  = f"${float(prior):.2f}" if prior else "—"
            pl     = float(p["unrealized_pl"])
            pl_pct = float(p["unrealized_plpc"]) * 100
            lines.append(
                f"| {sym} | {qty:g} (${qty * curr:,.0f}) | ${entry:.2f} | ${curr:.2f} | {prior} | ${pl:+,.2f} | {pl_pct:+.1f}% |"
            )
        if not _open:
            lines += [
                f"",
                f"⚠️ **The market is CLOSED. The price column is the last trade, which outside",
                f"regular hours can be a single thin pre/post-market print — it is NOT a settled",
                f"close and must never be recorded as one, quoted as a session move, or used to",
                f"decide whether a trailing stop has fired.** Alpaca trailing stops evaluate on",
                f"regular-hours trades only. Use the **Prior Settled Close** column for anything",
                f"written into memory; re-read live at `market_open`.",
            ]
    else:
        lines.append("*No open positions.*")

    # Reconcile both books against the broker before anything downstream sizes a
    # trade off this file. Wrapped in try/except on purpose: this is a diagnostic
    # layer inside a live trading routine, and it must never be the reason
    # market_close fails to produce a snapshot.
    try:
        from scripts.position_reconciler import reconcile, format_report
        _repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        _rec = reconcile(positions, _repo, "Rocket", "Bull")
        lines += ["", "---", ""] + format_report(_rec, positions)
    except Exception as _exc:
        lines += [
            "", "---", "", "## Position Reconciliation", "",
            f"⚠️ Reconciliation unavailable ({_exc}). Ownership is UNVERIFIED this",
            "session — confirm manually before sizing any trade.", "",
        ]

    lines += [
        f"",
        f"---",
        f"",
        f"## Open Orders",
        f"",
    ]

    if orders:
        lines += [
            f"| Order ID | Symbol | Side | Qty | Type | Status |",
            f"|----------|--------|------|-----|------|--------|",
        ]
        for o in orders:
            lines.append(
                f"| {o['id'][:8]}… | {o['symbol']} | {o['side']} | "
                f"{o.get('qty','?')} | {o['type']} | {o['status']} |"
            )
    else:
        lines.append("*No pending orders.*")

    lines += [
        f"",
        f"---",
        f"",
        f"## Weekly Trade Count",
        f"",
        f"Trades placed this week: {weekly_trades} / 5 max",
        f"Market open: {'Yes' if is_market_open() else 'No'}",
    ]

    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    if not os.environ.get("ALPACA_API_KEY") or not os.environ.get("ALPACA_SECRET_KEY"):
        print("ERROR: ALPACA_API_KEY and ALPACA_SECRET_KEY must be set.")
        sys.exit(1)

    print("Syncing portfolio state from Alpaca...")
    snapshot = build_snapshot()

    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
    with open(MEMORY_FILE, "w") as f:
        f.write(snapshot)

    print(f"Written to {MEMORY_FILE}")
    print()

    # Also print summary to stdout for agent context
    for line in snapshot.split("\n")[:25]:
        print(line)
