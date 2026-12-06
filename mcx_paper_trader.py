#!/usr/bin/env python3
"""
MCX Intraday Virtual Paper Trading & Capital Protection Engine (₹1,00,000 Capital).
Trades ONLY high-conviction setups passing ORB + EMA + Anti-Chase RSI + Shock/NFP Risk filters.
Manages partial exits, breakeven SL, ATR trailing stops, transaction fees, and 23:40 IST square-off.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import math
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT_DIR = Path(__file__).resolve().parent
STATE_FILE = ROOT_DIR / "state" / "portfolio_state.json"
REPORTS_DIR = ROOT_DIR / "reports"

ANALYST_SCRIPTS = Path.home() / ".gemini" / "config" / "skills" / "commodity-market-analyst" / "scripts"
ALPHA_SCRIPTS = Path.home() / ".gemini" / "config" / "skills" / "mcx-alpha-execution" / "scripts"
for p in (ANALYST_SCRIPTS, ALPHA_SCRIPTS, ROOT_DIR):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from commodity_scan import IST, MACRO_TICKERS, YAHOO_COMMODITIES, fetch_tradingview_futures, fetch_yahoo_chart  # noqa: E402
from commodity_setup import calc_atr, calc_ema, calc_wilder_rsi  # noqa: E402
from position_sizer import MCX_RETAIL_CONTRACTS  # noqa: E402
import portfolio_render as pr  # noqa: E402

STARTING_CAPITAL = 100_000.0
MAX_MARGIN_UTIL = 0.65
BASE_RISK_PCT = 1.5
# Only backtest-positive commodities from 3mo walk-forward audit
ALLOWED_COMMODITIES = {
    "CRUDEOIL": "CRUDEOILM",
    "GOLD": "GOLDPETAL",
    "NATURALGAS": "NATGASMINI",
}


def now_ist() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc).astimezone(IST)


def fmt_ist(d: dt.datetime) -> str:
    return d.strftime("%Y-%m-%d %H:%M IST")


MCX_HOLIDAYS_2026 = {"2026-12-25"}


def is_mcx_open(d: Optional[dt.datetime] = None) -> bool:
    t = d or now_ist()
    if t.weekday() >= 5:  # Saturday / Sunday
        return False
    if t.strftime("%Y-%m-%d") in MCX_HOLIDAYS_2026:
        return False
    hhmm = t.strftime("%H:%M")
    return "09:00" <= hhmm <= "23:55"


def new_initial_state() -> Dict[str, Any]:
    t = now_ist()
    t_str = fmt_ist(t)
    return {
        "started_at_ist": t_str,
        "session_date_ist": t.strftime("%Y-%m-%d"),
        "market_close_ist": f"{t.strftime('%Y-%m-%d')} 23:55 IST",
        "auto_squareoff_ist": f"{t.strftime('%Y-%m-%d')} 23:40 IST",
        "last_updated_ist": t_str,
        "starting_capital": STARTING_CAPITAL,
        "equity": STARTING_CAPITAL,
        "cash_inr": STARTING_CAPITAL,
        "margin_used_inr": 0.0,
        "realized_pnl_inr": 0.0,
        "unrealized_pnl_inr": 0.0,
        "total_fees_inr": 0.0,
        "peak_equity": STARTING_CAPITAL,
        "max_drawdown_pct": 0.0,
        "wins": 0,
        "losses": 0,
        "macro_regime": "INITIALIZING",
        "shock_mode": False,
        "open_trades": [],
        "closed_trades": [],
        "equity_history": [{"time_ist": t_str, "equity": STARTING_CAPITAL}],
        "decision_logs": [
            {"time_ist": t_str, "message": "Initialized ₹1,00,000 MCX Intraday Paper Trading Portfolio (Session until 23:55 IST)."}
        ],
    }


def load_state(reset: bool = False) -> Dict[str, Any]:
    if not reset and STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    st = new_initial_state()
    save_state(st)
    return st


def save_state(state: Dict[str, Any]) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    tmp.replace(STATE_FILE)


def add_log(state: Dict[str, Any], msg: str, t_str: str) -> None:
    logs = state.setdefault("decision_logs", [])
    if logs and logs[-1].get("message") == msg:
        logs[-1]["time_ist"] = t_str
        return
    logs.append({"time_ist": t_str, "message": msg})
    state["decision_logs"] = logs[-80:]


def calc_trade_pnl_inr(trade: Dict[str, Any], price_inr: float, lots: int) -> float:
    mult = trade["lot_multiplier"]
    if trade["side"] == "LONG":
        diff = price_inr - trade["entry_inr"]
    else:
        diff = trade["entry_inr"] - price_inr
    return diff * mult * lots


def close_trade_lots(
    state: Dict[str, Any],
    trade: Dict[str, Any],
    exit_price: float,
    lots_to_close: int,
    reason: str,
    t_str: str,
) -> None:
    if lots_to_close <= 0:
        return
    gross_pnl = calc_trade_pnl_inr(trade, exit_price, lots_to_close)
    fee_share = round(trade["fee_per_lot_inr"] * lots_to_close, 2)
    net_pnl = round(gross_pnl - fee_share, 2)
    margin_release = round(trade["margin_per_lot_inr"] * lots_to_close, 2)

    state["cash_inr"] = round(state["cash_inr"] + margin_release + net_pnl, 2)
    state["realized_pnl_inr"] = round(state["realized_pnl_inr"] + net_pnl, 2)
    state["total_fees_inr"] = round(state["total_fees_inr"] + fee_share, 2)

    if lots_to_close >= trade["lots_open"]:
        if net_pnl + trade.get("partial_realized_inr", 0.0) >= 0:
            state["wins"] += 1
        else:
            state["losses"] += 1

    closed_rec = {
        "id": trade["id"],
        "commodity": trade["commodity"],
        "contract": trade["contract"],
        "side": trade["side"],
        "lots": lots_to_close,
        "margin_inr": margin_release,
        "entry_inr": trade["entry_inr"],
        "exit_inr": round(exit_price, 2),
        "exit_reason": reason,
        "gross_pnl_inr": round(gross_pnl, 2),
        "fees_inr": fee_share,
        "net_pnl_inr": net_pnl,
        "opened_at_ist": trade["opened_at_ist"],
        "closed_at_ist": t_str,
    }
    state["closed_trades"].append(closed_rec)
    add_log(
        state,
        f"CLOSED [{trade['contract']}] {trade['side']} x{lots_to_close} ({reason}) | "
        f"Entry ₹{trade['entry_inr']:,.2f} -> Exit ₹{exit_price:,.2f} | Net P&L: {pr.fmt_signed_inr(net_pnl)}",
        t_str,
    )

    trade["lots_open"] -= lots_to_close
    trade["margin_locked_inr"] = round(trade["margin_per_lot_inr"] * trade["lots_open"], 2)
    trade["partial_realized_inr"] = round(trade.get("partial_realized_inr", 0.0) + net_pnl, 2)


def mark_to_market_and_manage(state: Dict[str, Any], live_prices: Dict[str, float], t: dt.datetime) -> None:
    t_str = fmt_ist(t)
    hhmm = t.strftime("%H:%M")
    remaining: List[Dict[str, Any]] = []

    for tr in state["open_trades"]:
        p = live_prices.get(tr["tv_symbol"])
        if not p:
            remaining.append(tr)
            continue

        tr["live_inr"] = round(p, 2)
        side = tr["side"]

        # Track best favorable price for ATR trailing
        if side == "LONG":
            tr["best_inr"] = max(tr.get("best_inr", tr["entry_inr"]), p)
        else:
            tr["best_inr"] = min(tr.get("best_inr", tr["entry_inr"]), p)

        # 1. Force Square-Off before MCX close (23:40 IST onward)
        if hhmm >= "23:40":
            close_trade_lots(state, tr, p, tr["lots_open"], "EOD_2340_SQUARE_OFF", t_str)
            continue

        # 2. Check Stop-Loss / Trailing Stop first (conservative)
        sl_hit = (side == "LONG" and p <= tr["sl_inr"]) or (side == "SHORT" and p >= tr["sl_inr"])
        if sl_hit:
            reason = "BREAKEVEN_TRAIL_STOP" if tr.get("breakeven_armed") else "STOP_LOSS"
            close_trade_lots(state, tr, tr["sl_inr"], tr["lots_open"], reason, t_str)
            continue

        # 3. Check T1 Partial Exit (1.5R) or Breakeven Arming
        t1_hit = (side == "LONG" and p >= tr["t1_inr"]) or (side == "SHORT" and p <= tr["t1_inr"])
        if t1_hit and not tr.get("t1_done"):
            tr["t1_done"] = True
            tr["breakeven_armed"] = True
            if tr["lots_open"] >= 2:
                half = tr["lots_open"] // 2
                close_trade_lots(state, tr, tr["t1_inr"], half, "T1_PARTIAL_1.5R", t_str)
            # Move SL to breakeven (+ small fee cushion)
            tr["sl_inr"] = tr["entry_inr"]
            add_log(
                state,
                f"TRAIL ARMED [{tr['contract']}] reached T1 ₹{tr['t1_inr']:,.2f} -> SL moved to Breakeven ₹{tr['entry_inr']:,.2f}",
                t_str,
            )

        # 4. Pre-Event Open-Trade Protection (US NFP/CPI window 18:35-19:15 IST)
        # If open trade is in profit (>= +0.2R) before binary spike, lock Breakeven immediately
        risk_pts = abs(tr["entry_inr"] - tr["initial_sl_inr"])
        gain_pts = (p - tr["entry_inr"]) if side == "LONG" else (tr["entry_inr"] - p)
        if ("18:35" <= hhmm <= "19:15") and not tr.get("breakeven_armed") and risk_pts > 0 and gain_pts >= 0.20 * risk_pts:
            tr["breakeven_armed"] = True
            tr["sl_inr"] = tr["entry_inr"]
            add_log(
                state,
                f"PRE-EVENT SHIELD [{tr['contract']}] profit >= +0.20R ahead of US macro spike -> SL locked at Breakeven ₹{tr['entry_inr']:,.2f}",
                t_str,
            )

        # 5. Arm breakeven early: +0.85R in Shock Mode (faster snapback defense), +1.15R in Normal Mode
        be_trigger_r = 0.85 if state.get("shock_mode") else 1.15
        if not tr.get("breakeven_armed") and risk_pts > 0 and gain_pts >= be_trigger_r * risk_pts:
            tr["breakeven_armed"] = True
            tr["sl_inr"] = tr["entry_inr"]
            add_log(
                state,
                f"RISK-FREE [{tr['contract']}] +{be_trigger_r:.2f}R reached -> SL shifted to Breakeven ₹{tr['entry_inr']:,.2f}",
                t_str,
            )

        # 5. Trail SL dynamically with 1.3x ATR once breakeven is armed
        if tr.get("breakeven_armed"):
            atr_pts = tr.get("atr_inr") or risk_pts
            if side == "LONG":
                tr["sl_inr"] = round(max(tr["sl_inr"], tr["best_inr"] - 1.3 * atr_pts), 2)
            else:
                tr["sl_inr"] = round(min(tr["sl_inr"], tr["best_inr"] + 1.3 * atr_pts), 2)

        # 6. Check Final T2 Target (2.8R)
        t2_hit = (side == "LONG" and p >= tr["t2_inr"]) or (side == "SHORT" and p <= tr["t2_inr"])
        if t2_hit and tr["lots_open"] > 0:
            close_trade_lots(state, tr, tr["t2_inr"], tr["lots_open"], "T2_TARGET_2.8R", t_str)
            continue

        if tr["lots_open"] > 0:
            tr["unrealized_pnl_inr"] = round(calc_trade_pnl_inr(tr, p, tr["lots_open"]), 2)
            remaining.append(tr)

    state["open_trades"] = remaining

    # Recompute account totals
    margin_used = round(sum(tr["margin_locked_inr"] for tr in state["open_trades"]), 2)
    unrealized = round(sum(tr["unrealized_pnl_inr"] for tr in state["open_trades"]), 2)
    equity = round(state["cash_inr"] + margin_used + unrealized, 2)

    state["margin_used_inr"] = margin_used
    state["unrealized_pnl_inr"] = unrealized
    state["equity"] = equity
    state["peak_equity"] = round(max(state.get("peak_equity", STARTING_CAPITAL), equity), 2)
    dd = ((state["peak_equity"] - equity) / state["peak_equity"]) * 100.0 if state["peak_equity"] > 0 else 0.0
    state["max_drawdown_pct"] = round(max(state.get("max_drawdown_pct", 0.0), dd), 2)
    state["last_updated_ist"] = t_str

    hist = state.setdefault("equity_history", [])
    if not hist or hist[-1]["time_ist"] != t_str:
        hist.append({"time_ist": t_str, "equity": equity})
        state["equity_history"] = hist[-120:]


def evaluate_and_trade(state: Dict[str, Any], allow_new_entries: bool = True) -> Dict[str, Any]:
    t = now_ist()
    t_str = fmt_ist(t)
    hhmm = t.strftime("%H:%M")

    # Fetch all live MCX + Yahoo 15m/1h/1d + Macro concurrently
    tv_syms = [MCX_RETAIL_CONTRACTS[c]["tv_symbol"] for c in ALLOWED_COMMODITIES.values()]
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
        tv_fut = pool.submit(fetch_tradingview_futures, tv_syms)
        macro_futs = {pool.submit(fetch_yahoo_chart, m["ticker"], "1d", "1mo"): mk for mk, m in MACRO_TICKERS.items()}
        f15m = {pool.submit(fetch_yahoo_chart, YAHOO_COMMODITIES[k]["ticker"], "15m", "5d"): k for k in ALLOWED_COMMODITIES}
        f1h = {pool.submit(fetch_yahoo_chart, YAHOO_COMMODITIES[k]["ticker"], "1h", "1mo"): k for k in ALLOWED_COMMODITIES}
        f1d = {pool.submit(fetch_yahoo_chart, YAHOO_COMMODITIES[k]["ticker"], "1d", "6mo"): k for k in ALLOWED_COMMODITIES}

        tv_data = tv_fut.result()
        macro = {mk: fut.result() for fut, mk in macro_futs.items()}
        d15m = {k: fut.result().get("candles", []) for fut, k in f15m.items()}
        d1h = {k: fut.result().get("candles", []) for fut, k in f1h.items()}
        d1d = {k: fut.result().get("candles", []) for fut, k in f1d.items()}

    live_prices = {sym: float(d["close"]) for sym, d in tv_data.items() if isinstance(d, dict) and d.get("close")}
    mark_to_market_and_manage(state, live_prices, t)

    vix_chg = (macro.get("VIX") or {}).get("day_chg_pct") or 0.0
    dxy_chg = (macro.get("DXY") or {}).get("day_chg_pct") or 0.0
    usdinr = (macro.get("USDINR") or {}).get("price") or 92.9
    shock_mode = abs(vix_chg) >= 7.0 or abs(dxy_chg) >= 0.45

    state["shock_mode"] = shock_mode
    state["macro_regime"] = f"{'SHOCK_VOLATILITY' if shock_mode else 'NORMAL'} | VIX {vix_chg:+.2f}% | DXY {dxy_chg:+.2f}% | USDINR ₹{usdinr:.2f}"

    if not allow_new_entries:
        save_state(state)
        pr.render_all(state, REPORTS_DIR)
        return state

    if not is_mcx_open(t):
        add_log(state, "MARKET CLOSED: Waiting for next MCX Open (Mon-Fri 09:00 IST).", t_str)
        save_state(state)
        pr.render_all(state, REPORTS_DIR)
        return state

    today_str = t.strftime("%Y-%m-%d")
    if state.get("session_date_ist") != today_str:
        state["session_date_ist"] = today_str
        state["market_close_ist"] = f"{today_str} 23:55 IST"
        state["auto_squareoff_ist"] = f"{today_str} 23:40 IST"
        add_log(state, f"NEW MCX SESSION STARTED ({today_str} 09:00 IST) — tracking 09:00-09:45 IST Opening Range.", t_str)

    # No new entries after 22:30 IST (less than 70 mins before close) or right in NFP window 18:45-19:15 IST
    if hhmm >= "22:30":
        add_log(state, "NO NEW ENTRY: Past 22:30 IST cutoff (avoiding late-session illiquidity before 23:40 square-off).", t_str)
        save_state(state)
        pr.render_all(state, REPORTS_DIR)
        return state

    if "18:45" <= hhmm <= "19:15":
        add_log(state, "WAIT (EVENT BLACKOUT): High-impact US macro / NFP window (18:45-19:15 IST) — waiting for spike to settle.", t_str)
        save_state(state)
        pr.render_all(state, REPORTS_DIR)
        return state

    # Strict Capital & Risk Budget
    eff_risk_pct = BASE_RISK_PCT * (0.6 if shock_mode else 1.0)
    max_risk_inr = state["equity"] * (eff_risk_pct / 100.0)
    usable_margin_cap = state["equity"] * MAX_MARGIN_UTIL
    available_margin = min(state["cash_inr"], max(0.0, usable_margin_cap - state["margin_used_inr"]))

    open_commodities = {tr["commodity"] for tr in state["open_trades"]}
    today_str = t.strftime("%Y-%m-%d")

    candidates_evaluated = 0
    trades_opened = 0

    for comm, contract_key in ALLOWED_COMMODITIES.items():
        if comm in open_commodities:
            continue
        spec = MCX_RETAIL_CONTRACTS[contract_key]
        tv_sym = spec["tv_symbol"]
        mcx_d = tv_data.get(tv_sym)
        if not mcx_d or not mcx_d.get("close"):
            continue
        mcx_price = float(mcx_d["close"])

        c15 = d15m[comm]
        c1h = d1h[comm]
        c1d = d1d[comm]
        if len(c15) < 25 or len(c1h) < 55 or len(c1d) < 25:
            continue

        candidates_evaluated += 1
        cl15 = [c["close"] for c in c15]
        cl1h = [c["close"] for c in c1h]
        cl1d = [c["close"] for c in c1d]

        g_price = cl15[-1]
        ema20_15 = calc_ema(cl15, 20)
        ema20_1h = calc_ema(cl1h, 20)
        ema50_1h = calc_ema(cl1h, 50)
        ema20_1d = calc_ema(cl1d, 20)
        rsi15 = calc_wilder_rsi(cl15, 14) or 50.0
        rsi1h = calc_wilder_rsi(cl1h, 14) or 50.0
        atr1h = calc_atr(c1h, 14) or (g_price * 0.008)

        today_15 = [c for c in c15 if c["time_ist"].startswith(today_str) and c["time_ist"] >= f"{today_str} 09:00"]
        if len(today_15) < 4:
            continue
        orb_hi = max(c["high"] for c in today_15[:3])
        orb_lo = min(c["low"] for c in today_15[:3])

        ratio = mcx_price / g_price if g_price > 0 else 1.0
        mcx_atr_1h = atr1h * ratio

        # Strict Qualification Gate ("agr thik lge tab hi invest krna nhi to nhi")
        side: Optional[str] = None
        reject_reason: Optional[str] = None

        if g_price > orb_hi and ema20_1h and g_price > ema20_1h and ema20_1d and g_price > ema20_1d:
            if rsi1h > 68.0 or rsi15 > 72.0:
                reject_reason = f"Overbought (1H RSI {rsi1h:.1f}, 15m RSI {rsi15:.1f}) — skipping chase"
            elif ema20_15 and (g_price - ema20_15) / g_price > 0.009:
                reject_reason = f"Extended above 15m EMA20 (+{((g_price-ema20_15)/g_price)*100:.2f}%) — waiting pullback"
            else:
                side = "LONG"
        elif g_price < orb_lo and ema20_1h and g_price < ema20_1h and ema20_1d and g_price < ema20_1d:
            if rsi1h < 33.0 or rsi15 < 30.0:
                reject_reason = f"Oversold (1H RSI {rsi1h:.1f}, 15m RSI {rsi15:.1f}) — avoiding short-into-bounce trap"
            elif ema20_15 and (ema20_15 - g_price) / g_price > 0.009:
                reject_reason = f"Extended below 15m EMA20 (-{((ema20_15-g_price)/g_price)*100:.2f}%) — waiting pullback"
            else:
                side = "SHORT"
        else:
            reject_reason = f"No clean ORB + 1H/1D EMA20 alignment (1H RSI {rsi1h:.1f}, 15m RSI {rsi15:.1f})"

        if not side:
            add_log(state, f"SKIPPED [{contract_key}]: {reject_reason}.", t_str)
            continue

        # Size lots strictly within shock-adjusted risk & margin cap
        sl_mult = 1.8 if shock_mode else 1.4
        sl_pts = round(mcx_atr_1h * sl_mult, 2)
        risk_per_lot = sl_pts * spec["lot_multiplier"]
        margin_per_lot = round(mcx_price * spec["lot_multiplier"] * spec["margin_pct"], 2)

        lots_risk = math.floor(max_risk_inr / risk_per_lot) if risk_per_lot > 0 else 0
        lots_margin = math.floor(available_margin / margin_per_lot) if margin_per_lot > 0 else 0
        lots = min(lots_risk, lots_margin)

        # Tier-1 Trend Leader 1-Lot Tolerance (up to 1.15% risk in Shock Mode) when margin fits
        tolerance_cap_inr = state["equity"] * 0.0115
        if lots == 0 and lots_margin >= 1 and risk_per_lot <= tolerance_cap_inr:
            lots = 1

        if lots <= 0:
            add_log(
                state,
                f"SKIPPED [{contract_key}] {side}: 1-lot risk ₹{risk_per_lot:,.0f} (cap ₹{tolerance_cap_inr:,.0f}) or margin ₹{margin_per_lot:,.0f} exceeds safe budget.",
                t_str,
            )
            continue

        sl_inr = round(mcx_price - sl_pts if side == "LONG" else mcx_price + sl_pts, 2)
        t1_inr = round(mcx_price + 1.5 * sl_pts if side == "LONG" else mcx_price - 1.5 * sl_pts, 2)
        t2_inr = round(mcx_price + 2.8 * sl_pts if side == "LONG" else mcx_price - 2.8 * sl_pts, 2)
        margin_locked = round(margin_per_lot * lots, 2)

        state["cash_inr"] = round(state["cash_inr"] - margin_locked, 2)
        available_margin = max(0.0, available_margin - margin_locked)

        trade_rec = {
            "id": f"{contract_key}-{t.strftime('%H%M%S')}",
            "commodity": comm,
            "contract": contract_key,
            "tv_symbol": tv_sym,
            "side": side,
            "lots_initial": lots,
            "lots_open": lots,
            "lot_multiplier": spec["lot_multiplier"],
            "margin_per_lot_inr": margin_per_lot,
            "margin_locked_inr": margin_locked,
            "fee_per_lot_inr": spec["est_roundtrip_fees_inr"],
            "entry_inr": round(mcx_price, 2),
            "live_inr": round(mcx_price, 2),
            "best_inr": round(mcx_price, 2),
            "initial_sl_inr": sl_inr,
            "sl_inr": sl_inr,
            "t1_inr": t1_inr,
            "t2_inr": t2_inr,
            "atr_inr": round(mcx_atr_1h, 2),
            "t1_done": False,
            "breakeven_armed": False,
            "unrealized_pnl_inr": 0.0,
            "partial_realized_inr": 0.0,
            "opened_at_ist": t_str,
            "rationale": f"ORB+1H/1D EMA20 aligned | 1H RSI {rsi1h:.1f}, 15m RSI {rsi15:.1f} | Risk ₹{risk_per_lot*lots:,.0f}",
        }
        state["open_trades"].append(trade_rec)
        trades_opened += 1
        add_log(
            state,
            f"OPENED [{contract_key}] {side} x{lots} @ ₹{mcx_price:,.2f} | Margin ₹{margin_locked:,.0f} | "
            f"SL ₹{sl_inr:,.2f} | T1 ₹{t1_inr:,.2f} | T2 ₹{t2_inr:,.2f}",
            t_str,
        )

    if trades_opened == 0 and not state["open_trades"]:
        add_log(
            state,
            f"CAPITAL PROTECTED (₹{state['equity']:,.2f} 100% Cash): Evaluated {candidates_evaluated} contracts — none passed strict Anti-Chase & Risk filters right now.",
            t_str,
        )

    # Refresh totals cleanly after any new entries
    mark_to_market_and_manage(state, live_prices, t)
    save_state(state)
    pr.render_all(state, REPORTS_DIR)
    return state


def main() -> None:
    parser = argparse.ArgumentParser(description="MCX ₹1L Paper Trading Portfolio Engine")
    parser.add_argument("action", nargs="?", default="run", choices=["run", "tick", "reset", "status"])
    args = parser.parse_args()

    if args.action == "reset":
        st = load_state(reset=True)
        st = evaluate_and_trade(st, allow_new_entries=True)
    elif args.action == "status":
        st = load_state(reset=False)
        pr.render_all(st, REPORTS_DIR)
    elif args.action == "tick":
        st = load_state(reset=False)
        st = evaluate_and_trade(st, allow_new_entries=False)
    else:
        st = load_state(reset=False)
        st = evaluate_and_trade(st, allow_new_entries=True)

    print(
        json.dumps(
            {
                "last_updated_ist": st["last_updated_ist"],
                "equity": st["equity"],
                "cash_inr": st["cash_inr"],
                "margin_used_inr": st["margin_used_inr"],
                "realized_pnl_inr": st["realized_pnl_inr"],
                "unrealized_pnl_inr": st["unrealized_pnl_inr"],
                "total_fees_inr": st["total_fees_inr"],
                "max_drawdown_pct": st["max_drawdown_pct"],
                "macro_regime": st["macro_regime"],
                "open_trades": st["open_trades"],
                "closed_trades": st["closed_trades"],
                "recent_logs": st["decision_logs"][-8:],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
