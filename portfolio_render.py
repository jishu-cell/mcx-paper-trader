#!/usr/bin/env python3
"""
Renders Dark-Mode HTML Portfolio (reports/portfolio.html),
pure-SVG Banner, Positions Board & Equity Curve for GitHub Markdown,
and root README.md for https://github.com/jishu-cell/mcx-paper-trader.
"""

from __future__ import annotations

import html
from pathlib import Path
from typing import Any, Dict, List


def fmt_inr(val: float) -> str:
    sign = "-" if val < 0 else ""
    return f"{sign}₹{abs(val):,.2f}"


def fmt_signed_inr(val: float) -> str:
    if val > 0:
        return f"+₹{val:,.2f}"
    if val < 0:
        return f"-₹{abs(val):,.2f}"
    return "₹0.00"


def pnl_color(val: float) -> str:
    return "#22c55e" if val >= 0 else "#ef4444"


def build_svg_equity_chart(history: List[Dict[str, Any]], start_cap: float = 100000.0, inline: bool = True) -> str:
    pts = history[-60:] if len(history) >= 2 else (history + history if history else [{"equity": start_cap}])
    w, h, pad_l, pad_r, pad_t, pad_b = 920, 220, 72, 28, 34, 30
    vals = [p["equity"] for p in pts]
    lo = min(min(vals), start_cap) * 0.996
    hi = max(max(vals), start_cap) * 1.004
    if hi - lo < 400:
        lo -= 200.0
        hi += 200.0

    xy = []
    n = len(vals)
    for idx, v in enumerate(vals):
        x = pad_l + (idx / max(n - 1, 1)) * (w - pad_l - pad_r)
        y = h - pad_b - ((v - lo) / (hi - lo)) * (h - pad_t - pad_b)
        xy.append((x, y))

    poly_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    area_pts = f"{xy[0][0]:.1f},{h-pad_b} {poly_pts} {xy[-1][0]:.1f},{h-pad_b}"
    base_y = h - pad_b - ((start_cap - lo) / (hi - lo)) * (h - pad_t - pad_b)
    last_val = vals[-1]
    line_col = "#22c55e" if last_val >= start_cap else "#ef4444"
    fill_col = "rgba(34,197,94,0.16)" if last_val >= start_cap else "rgba(239,68,68,0.16)"
    bg = "" if inline else f'<rect width="{w}" height="{h}" rx="12" fill="#0b1120" stroke="#1e293b"/>'
    xmlns = "" if inline else 'xmlns="http://www.w3.org/2000/svg" '

    return (
        f'<svg {xmlns}viewBox="0 0 {w} {h}" class="chart-svg">'
        f"{bg}"
        f'<text x="{pad_l}" y="20" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="700">'
        f'MCX PORTFOLIO EQUITY CURVE  |  Current: {html.escape(fmt_inr(last_val))}  |  Min: {html.escape(fmt_inr(min(vals)))}  |  Max: {html.escape(fmt_inr(max(vals)))}</text>'
        f'<line x1="{pad_l}" y1="{base_y:.1f}" x2="{w-pad_r}" y2="{base_y:.1f}" stroke="#475569" stroke-dasharray="5 5" stroke-width="1.2"/>'
        f'<text x="8" y="{base_y+4:.1f}" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="10">₹1.00L</text>'
        f'<polygon fill="{fill_col}" points="{area_pts}"/>'
        f'<polyline fill="none" stroke="{line_col}" stroke-width="2.8" points="{poly_pts}"/>'
        f'<circle cx="{xy[-1][0]:.1f}" cy="{xy[-1][1]:.1f}" r="4.5" fill="{line_col}" stroke="#0b1120" stroke-width="1.5"/>'
        f"</svg>"
    )


def render_banner_svg(state: Dict[str, Any], out_path: Path) -> None:
    start = state["starting_capital"]
    eq = state["equity"]
    net = eq - start
    net_pct = (net / start) * 100.0 if start else 0.0
    col = pnl_color(net)
    closed = state.get("closed_trades", [])
    wins = state.get("wins", 0)
    losses = state.get("losses", 0)
    wr = (wins / (wins + losses) * 100.0) if (wins + losses) else 0.0
    reg = html.escape(str(state.get("macro_regime", "N/A")))

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 215">
  <rect width="920" height="215" rx="14" fill="#0b1120" stroke="#1e293b"/>
  <text x="24" y="34" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="700">MCX COMMODITY LIVE PAPER PORTFOLIO (₹1,00,000)</text>
  <text x="24" y="54" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">Updated: {html.escape(state['last_updated_ist'])}  |  {reg}</text>
  <rect x="705" y="18" width="192" height="28" rx="14" fill="#1e293b"/>
  <text x="801" y="36" text-anchor="middle" fill="#38bdf8" font-family="Segoe UI, Arial, sans-serif" font-size="11.5" font-weight="700">Auto Square-Off: 23:40 IST</text>
  <rect x="24" y="76" width="210" height="112" rx="10" fill="#111827" stroke="#1f2937"/>
  <text x="38" y="98" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="700">TOTAL EQUITY</text>
  <text x="38" y="132" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="23" font-weight="700">{html.escape(fmt_inr(eq))}</text>
  <text x="38" y="160" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">Start: ₹1,00,000.00</text>
  <rect x="246" y="76" width="210" height="112" rx="10" fill="#111827" stroke="#1f2937"/>
  <text x="260" y="98" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="700">NET P&amp;L (AFTER FEES)</text>
  <text x="260" y="132" fill="{col}" font-family="Segoe UI, Arial, sans-serif" font-size="23" font-weight="700">{html.escape(fmt_signed_inr(net))}</text>
  <text x="260" y="160" fill="{col}" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="700">{net_pct:+.2f}%</text>
  <rect x="468" y="76" width="210" height="112" rx="10" fill="#111827" stroke="#1f2937"/>
  <text x="482" y="98" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="700">CASH / MARGIN LOCKED</text>
  <text x="482" y="132" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="700">{html.escape(fmt_inr(state['cash_inr']))}</text>
  <text x="482" y="160" fill="#38bdf8" font-family="Segoe UI, Arial, sans-serif" font-size="12">Margin: {html.escape(fmt_inr(state['margin_used_inr']))}</text>
  <rect x="690" y="76" width="206" height="112" rx="10" fill="#111827" stroke="#1f2937"/>
  <text x="704" y="98" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="700">TRADES &amp; RISK</text>
  <text x="704" y="132" fill="#38bdf8" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="700">{wr:.1f}% Win ({wins}W-{losses}L)</text>
  <text x="704" y="160" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">Open: {len(state.get('open_trades', []))}  |  Max DD: {state['max_drawdown_pct']:.2f}%</text>
</svg>"""
    out_path.write_text(svg, encoding="utf-8")


def render_positions_svg(state: Dict[str, Any], out_path: Path) -> None:
    opens = state.get("open_trades", [])
    h = 92 + max(1, len(opens)) * 54
    rows_svg = ""
    if not opens:
        rows_svg = '<text x="460" y="112" text-anchor="middle" fill="#64748b" font-family="Segoe UI, Arial, sans-serif" font-size="13">No Active Open Positions — Capital Safely Protected in Cash.</text>'
    else:
        for idx, tr in enumerate(opens):
            y = 84 + idx * 54
            u = tr.get("unrealized_pnl_inr", 0.0)
            col = pnl_color(u)
            s_bg = "#14532d" if tr["side"] == "LONG" else "#7f1d1d"
            s_fg = "#86efac" if tr["side"] == "LONG" else "#fca5a5"
            rows_svg += (
                f'<rect x="20" y="{y}" width="880" height="44" rx="8" fill="#111827" stroke="#1f2937"/>'
                f'<rect x="30" y="{y+11}" width="54" height="22" rx="4" fill="{s_bg}"/>'
                f'<text x="57" y="{y+26}" text-anchor="middle" fill="{s_fg}" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="700">{tr["side"]}</text>'
                f'<text x="98" y="{y+27}" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="13.5" font-weight="700">{html.escape(tr["contract"])} (x{tr["lots_open"]})</text>'
                f'<text x="275" y="{y+27}" fill="#cbd5e1" font-family="Segoe UI, Arial, sans-serif" font-size="12.5">Margin: {html.escape(fmt_inr(tr["margin_locked_inr"]))}</text>'
                f'<text x="435" y="{y+27}" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12.5">Entry: ₹{tr["entry_inr"]:,.2f} → Live: ₹{tr["live_inr"]:,.2f}</text>'
                f'<text x="720" y="{y+27}" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="11.5">SL ₹{tr["sl_inr"]:,.1f} / T1 ₹{tr["t1_inr"]:,.1f}</text>'
                f'<text x="890" y="{y+27}" text-anchor="end" fill="{col}" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700">{html.escape(fmt_signed_inr(u))}</text>'
            )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 {h}">
  <rect width="920" height="{h}" rx="14" fill="#0b1120" stroke="#1e293b"/>
  <text x="24" y="34" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="700">ACTIVE OPEN MCX POSITIONS ({len(opens)})</text>
  <text x="24" y="54" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="11.5">Unrealized Open P&amp;L: {html.escape(fmt_signed_inr(state.get('unrealized_pnl_inr', 0.0)))}  |  Realized P&amp;L: {html.escape(fmt_signed_inr(state.get('realized_pnl_inr', 0.0)))}</text>
  {rows_svg}
</svg>"""
    out_path.write_text(svg, encoding="utf-8")


def render_markdown_readme(state: Dict[str, Any], out_path: Path, asset_prefix: str = "./reports/") -> None:
    start = state["starting_capital"]
    eq = state["equity"]
    net = eq - start
    net_pct = (net / start) * 100.0 if start else 0.0
    dot = "🟢" if net >= 0 else "🔴"

    diff_lines = [
        f"{'+' if net >= 0 else '-'} EQUITY  | {fmt_inr(eq)} | Net P&L: {fmt_signed_inr(net)} ({net_pct:+.2f}%) | Cash: {fmt_inr(state['cash_inr'])} | Margin: {fmt_inr(state['margin_used_inr'])}"
    ]
    for tr in state.get("open_trades", []):
        u = tr.get("unrealized_pnl_inr", 0.0)
        sign = "+" if u >= 0 else "-"
        diff_lines.append(
            f"{sign} OPEN [{tr['contract']}] {tr['side']} x{tr['lots_open']} | Entry ₹{tr['entry_inr']:,.2f} -> Live ₹{tr['live_inr']:,.2f} | P&L: {fmt_signed_inr(u)}"
        )

    open_tbl = ""
    for tr in state.get("open_trades", []):
        u = tr.get("unrealized_pnl_inr", 0.0)
        d = "🟢" if u >= 0 else "🔴"
        open_tbl += (
            f"| **{tr['contract']}** (`{tr['commodity']}`) | {tr['side']} (x{tr['lots_open']}) | {fmt_inr(tr['margin_locked_inr'])} | "
            f"₹{tr['entry_inr']:,.2f} | **₹{tr['live_inr']:,.2f}** | ₹{tr['sl_inr']:,.2f} | ₹{tr['t1_inr']:,.2f} / ₹{tr['t2_inr']:,.2f} | {d} **{fmt_signed_inr(u)}** |\n"
        )
    if not open_tbl:
        open_tbl = "| *None* | - | - | - | - | - | - | Capital protected in cash |\n"

    closed_tbl = ""
    for cl in reversed(state.get("closed_trades", [])[-20:]):
        npnl = cl.get("net_pnl_inr", 0.0)
        d = "🟢" if npnl >= 0 else "🔴"
        closed_tbl += (
            f"| **{cl['contract']}** | {cl['side']} x{cl['lots']} | ₹{cl['entry_inr']:,.2f} → ₹{cl['exit_inr']:,.2f} | "
            f"{cl['exit_reason']} | ₹{cl['fees_inr']:,.2f} | {d} **{fmt_signed_inr(npnl)}** | {cl['closed_at_ist']} |\n"
        )
    if not closed_tbl:
        closed_tbl = "| *None yet* | - | - | - | - | - | - |\n"

    logs_md = "\n".join(f"- **[{l['time_ist']}]** {l['message']}" for l in reversed(state.get("decision_logs", [])[-20:]))

    md = f"""# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary]({asset_prefix}portfolio_banner.svg)

![Active Open Positions]({asset_prefix}positions_board.svg)

![Portfolio Equity Curve]({asset_prefix}equity_chart.svg)

- **Updated:** `{state['last_updated_ist']}` | **Macro Regime:** `{state['macro_regime']}`
- **Portfolio Value:** `₹1,00,000.00` → **`{fmt_inr(eq)}`** ({dot} **Net P&L:** `{fmt_signed_inr(net)}` / `{net_pct:+.2f}%` | **Fees Paid:** `₹{state['total_fees_inr']:,.2f}`)

## Live Green/Red P&L Ticker
```diff
{chr(10).join(diff_lines)}
```

## Active Open Positions ({len(state.get('open_trades', []))})
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
{open_tbl}
## Recent Closed Trades ({len(state.get('closed_trades', []))})
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
{closed_tbl}
## Risk Manager & Decision Log
{logs_md}
"""
    out_path.write_text(md, encoding="utf-8")


def render_all(state: Dict[str, Any], out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    root_dir = out_dir.parent

    render_banner_svg(state, out_dir / "portfolio_banner.svg")
    render_positions_svg(state, out_dir / "positions_board.svg")
    (out_dir / "equity_chart.svg").write_text(build_svg_equity_chart(state.get("equity_history", []), state["starting_capital"], inline=False), encoding="utf-8")
    render_markdown_readme(state, root_dir / "README.md", asset_prefix="./reports/")

    start = state["starting_capital"]
    eq = state["equity"]
    net_pnl = eq - start
    net_pct = (net_pnl / start) * 100.0 if start else 0.0
    pnl_cls = "pos" if net_pnl >= 0 else "neg"

    closed = state.get("closed_trades", [])
    wins = state.get("wins", 0)
    losses = state.get("losses", 0)
    total_cl = wins + losses
    win_rate = (wins / total_cl * 100.0) if total_cl else 0.0

    open_rows = ""
    for tr in state.get("open_trades", []):
        u = tr.get("unrealized_pnl_inr", 0.0)
        u_cls = "pos" if u >= 0 else "neg"
        s_cls = "s-long" if tr["side"] == "LONG" else "s-short"
        trail_tag = " [BE Armed]" if tr.get("breakeven_armed") else ""
        open_rows += (
            f"<tr><td><b>{html.escape(tr['contract'])}</b><br><small>{html.escape(tr['commodity'])} (x{tr['lots_open']})</small></td>"
            f"<td><span class='side {s_cls}'>{tr['side']}</span>{trail_tag}</td>"
            f"<td>{fmt_inr(tr['margin_locked_inr'])}</td>"
            f"<td>₹{tr['entry_inr']:,.2f}</td>"
            f"<td>₹{tr['live_inr']:,.2f}</td>"
            f"<td>₹{tr['sl_inr']:,.2f}</td>"
            f"<td>₹{tr['t1_inr']:,.2f} / ₹{tr['t2_inr']:,.2f}</td>"
            f"<td class='{u_cls}'>{fmt_signed_inr(u)}</td></tr>"
        )
    if not open_rows:
        open_rows = "<tr><td colspan='8' class='muted'>No active open positions (100% Cash Protected — awaiting clean setup).</td></tr>"

    closed_rows = ""
    for cl in reversed(closed[-25:]):
        npnl = cl.get("net_pnl_inr", 0.0)
        c_cls = "pos" if npnl >= 0 else "neg"
        closed_rows += (
            f"<tr><td><b>{html.escape(cl['contract'])}</b> ({cl['side']} x{cl['lots']})</td>"
            f"<td>₹{cl['entry_inr']:,.2f} → ₹{cl['exit_inr']:,.2f}</td>"
            f"<td>{html.escape(cl['exit_reason'])}</td>"
            f"<td>₹{cl['fees_inr']:,.2f}</td>"
            f"<td class='{c_cls}'>{fmt_signed_inr(npnl)}</td>"
            f"<td>{html.escape(cl['closed_at_ist'])}</td></tr>"
        )
    if not closed_rows:
        closed_rows = "<tr><td colspan='6' class='muted'>No closed trades yet today.</td></tr>"

    logs_html = "".join(
        f"<li><b>[{html.escape(l['time_ist'])}]</b> {html.escape(l['message'])}</li>"
        for l in reversed(state.get("decision_logs", [])[-30:])
    )

    svg_chart = build_svg_equity_chart(state.get("equity_history", []), start, inline=True)
    html_doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="60">
<title>MCX Commodity Paper Portfolio — ₹1,00,000</title>
<style>
  body {{ margin:0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background:#0b1120; color:#e2e8f0; }}
  .wrap {{ max-width: 1180px; margin: 0 auto; padding: 24px; }}
  .header {{ display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; border-bottom:1px solid #1e293b; padding-bottom:16px; margin-bottom:20px; }}
  .title {{ font-size:22px; font-weight:700; color:#f8fafc; }}
  .sub {{ font-size:13px; color:#94a3b8; }}
  .pill {{ background:#1e293b; color:#38bdf8; padding:6px 12px; border-radius:999px; font-size:12px; font-weight:600; }}
  .grid4 {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:14px; margin-bottom:18px; }}
  .card {{ background:#111827; border:1px solid #1f2937; border-radius:12px; padding:16px; }}
  .kpi-label {{ font-size:12px; color:#94a3b8; text-transform:uppercase; letter-spacing:0.04em; }}
  .big-num {{ font-size:24px; font-weight:700; margin:4px 0; color:#f8fafc; }}
  .pos {{ color:#22c55e; }}
  .neg {{ color:#ef4444; }}
  .muted {{ color:#64748b; text-align:center; padding:16px; }}
  .side {{ padding:2px 7px; border-radius:4px; font-size:11px; font-weight:700; }}
  .s-long {{ background:#14532d; color:#86efac; }}
  .s-short {{ background:#7f1d1d; color:#fca5a5; }}
  .chart-svg {{ width:100%; height:auto; display:block; }}
  h2 {{ font-size:16px; margin:20px 0 10px; color:#f1f5f9; }}
  table {{ width:100%; border-collapse:collapse; background:#111827; border:1px solid #1f2937; border-radius:10px; overflow:hidden; font-size:13px; }}
  th, td {{ padding:10px 12px; text-align:left; border-bottom:1px solid #1e293b; }}
  th {{ background:#0f172a; color:#94a3b8; font-weight:600; font-size:12px; text-transform:uppercase; }}
  ul.logs {{ margin:0; padding-left:18px; font-size:13px; color:#cbd5e1; line-height:1.6; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="header">
    <div>
      <div class="title">MCX Commodity Real-Time Paper Portfolio (Intraday Session)</div>
      <div class="sub">Updated: {html.escape(state['last_updated_ist'])} | {html.escape(state['macro_regime'])}</div>
    </div>
    <div class="pill">Auto Square-Off: 23:40 IST | Market Close: 23:55 IST</div>
  </div>
  <div class="grid4">
    <div class="card"><div class="kpi-label">Total Equity</div><div class="big-num">{fmt_inr(eq)}</div><div class="sub">Initial: ₹1,00,000.00</div></div>
    <div class="card"><div class="kpi-label">Net P&amp;L (After Fees)</div><div class="big-num {pnl_cls}">{fmt_signed_inr(net_pnl)}</div><div class="{pnl_cls}">{net_pct:+.2f}%</div></div>
    <div class="card"><div class="kpi-label">Cash / Margin Used</div><div class="big-num">{fmt_inr(state['cash_inr'])}</div><div class="sub">Margin Locked: {fmt_inr(state['margin_used_inr'])}</div></div>
    <div class="card"><div class="kpi-label">Win Rate &amp; Max DD</div><div class="big-num">{win_rate:.1f}%</div><div class="sub">{wins}W-{losses}L | Max DD: {state['max_drawdown_pct']:.2f}%</div></div>
  </div>
  <div class="card" style="margin-bottom:20px;">{svg_chart}</div>
  <h2>Active Open Positions ({len(state.get('open_trades', []))})</h2>
  <table>
    <thead><tr><th>Contract</th><th>Side</th><th>Margin</th><th>Entry</th><th>Live</th><th>Stop-Loss</th><th>T1 / T2</th><th>Unrealized P&amp;L</th></tr></thead>
    <tbody>{open_rows}</tbody>
  </table>
  <h2>Closed Trades Ledger ({len(closed)})</h2>
  <table>
    <thead><tr><th>Contract</th><th>Entry → Exit</th><th>Exit Reason</th><th>Fees</th><th>Net P&amp;L</th><th>Closed At</th></tr></thead>
    <tbody>{closed_rows}</tbody>
  </table>
  <h2>Risk Manager &amp; Strategy Decisions</h2>
  <div class="card"><ul class="logs">{logs_html}</ul></div>
</div>
</body>
</html>"""

    out_path = out_dir / "portfolio.html"
    out_path.write_text(html_doc, encoding="utf-8")
    return out_path
