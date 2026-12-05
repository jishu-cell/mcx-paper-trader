#!/usr/bin/env python3
"""
Real-Time 5-Second Live Price, Execution & GitHub Sync Watcher for MCX Paper Portfolio.
- Every 5 seconds: fetches live MCX prices and updates open MTM + SL/Breakeven/ATR Trail/T1/T2/23:40 square-off.
- Every 3 minutes: scans for fresh high-conviction entries passing Anti-Chase & Shock filters.
- Every 2 minutes (and on trade events): renders SVGs/README and pushes to GitHub.
- Stops automatically after 23:56 IST.
"""

from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent
LOGS_DIR = ROOT_DIR / "logs"
LOG_FILE = LOGS_DIR / "watcher.log"

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import mcx_paper_trader as mp  # noqa: E402
import portfolio_render as pr  # noqa: E402
from commodity_scan import fetch_tradingview_futures  # noqa: E402
from position_sizer import MCX_RETAIL_CONTRACTS  # noqa: E402


def log(msg: str) -> None:
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    line = f"[{mp.fmt_ist(mp.now_ist())}] {msg}"
    print(line, flush=True)
    try:
        with LOG_FILE.open("a", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except Exception:
        pass


def _hidden_startupinfo() -> Any:
    if os.name != "nt":
        return None
    si = subprocess.STARTUPINFO()
    si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    si.wShowWindow = 0  # SW_HIDE
    return si


def run_git(args: list[str], timeout: int = 20) -> subprocess.CompletedProcess[str]:
    """Run git silently without spawning visible CMD/conhost windows on Windows."""
    env = os.environ.copy()
    env["GCM_INTERACTIVE"] = "never"
    env["GIT_TERMINAL_PROMPT"] = "0"
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    return subprocess.run(
        ["git", *args],
        cwd=ROOT_DIR,
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        check=False,
        timeout=timeout,
        creationflags=flags,
        startupinfo=_hidden_startupinfo(),
    )


def git_sync_push(reason: str) -> None:
    try:
        if not (ROOT_DIR / ".git").exists():
            return
        run_git(["add", "state/", "reports/", "README.md"], timeout=15)
        diff = run_git(["diff", "--staged", "--quiet"], timeout=15)
        if diff.returncode != 0:
            run_git(["commit", "-m", f"MCX live sync ({reason})"], timeout=15)
            push = run_git(["push", "origin", "main"], timeout=30)
            if push.returncode == 0:
                log(f"GitHub synced ({reason})")
            else:
                log(f"GitHub push warn: {push.stderr.strip()[:120]}")
    except Exception as exc:
        log(f"Git sync error: {exc}")


def main() -> None:
    log("MCX 5s Live Watcher started (auto-stops after 23:56 IST).")
    tv_syms = [MCX_RETAIL_CONTRACTS[c]["tv_symbol"] for c in mp.ALLOWED_COMMODITIES.values()]
    last_full_scan = 0.0
    last_render = 0.0
    last_git_push = 0.0
    session_date = mp.now_ist().strftime("%Y-%m-%d")

    while True:
        t = mp.now_ist()
        if t.strftime("%Y-%m-%d") != session_date or t.strftime("%H:%M") >= "23:56":
            st = mp.load_state(reset=False)
            if st.get("open_trades"):
                tv = fetch_tradingview_futures(tv_syms)
                live = {s: float(d["close"]) for s, d in tv.items() if isinstance(d, dict) and d.get("close")}
                mp.mark_to_market_and_manage(st, live, t.replace(hour=23, minute=40))
                mp.save_state(st)
            pr.render_all(st, mp.REPORTS_DIR)
            git_sync_push("eod_close")
            log(f"MCX session ended. Final Equity: ₹{st['equity']:,.2f} | Net P&L: {pr.fmt_signed_inr(st['equity'] - st['starting_capital'])}.")
            break

        now_ts = time.time()
        try:
            st = mp.load_state(reset=False)
            prev_open_ids = {tr["id"] for tr in st.get("open_trades", [])}
            prev_closed_cnt = len(st.get("closed_trades", []))

            if now_ts - last_full_scan >= 180.0:
                st = mp.evaluate_and_trade(st, allow_new_entries=True)
                last_full_scan = time.time()
                last_render = time.time()
                new_open_ids = {tr["id"] for tr in st.get("open_trades", [])}
                log(
                    f"FULL SCAN | Equity: ₹{st['equity']:,.2f} | Cash: ₹{st['cash_inr']:,.2f} | "
                    f"Open: {len(new_open_ids)} | Closed: {len(st['closed_trades'])}"
                )
                if new_open_ids != prev_open_ids or len(st.get("closed_trades", [])) != prev_closed_cnt:
                    git_sync_push("trade_event")
                    last_git_push = time.time()
            else:
                tv = fetch_tradingview_futures(tv_syms)
                live = {s: float(d["close"]) for s, d in tv.items() if isinstance(d, dict) and d.get("close")}
                if live:
                    mp.mark_to_market_and_manage(st, live, t)
                    mp.save_state(st)
                    closed_changed = len(st.get("closed_trades", [])) != prev_closed_cnt
                    if closed_changed or (now_ts - last_render >= 30.0):
                        pr.render_all(st, mp.REPORTS_DIR)
                        last_render = time.time()
                    if closed_changed:
                        log(f"FAST TICK EXIT | Equity: ₹{st['equity']:,.2f} | Open: {len(st['open_trades'])}")
                        git_sync_push("fast_tick_exit")
                        last_git_push = time.time()

            if time.time() - last_git_push >= 120.0:
                pr.render_all(st, mp.REPORTS_DIR)
                git_sync_push("2m_live_sync")
                last_git_push = time.time()
        except Exception as exc:
            log(f"Watcher cycle error: {exc}")

        time.sleep(5)


if __name__ == "__main__":
    main()
