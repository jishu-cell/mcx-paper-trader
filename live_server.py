#!/usr/bin/env python3
"""
Real-Time MCX Live Trading Dashboard Web Server (http://127.0.0.1:8766).
Matches the CoinDCX Live Portfolio UI:
- Polls /api/state every 2 seconds without page reload
- Flashes Green/Red on live price ticks
- Live SL vs Target progress indicator, Breakeven/Trail status, and instant Refresh Now button
"""

from __future__ import annotations

import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict

ROOT_DIR = Path(__file__).resolve().parent
ANALYST_SCRIPTS = Path(r"C:\Users\91771\.gemini\config\skills\commodity-market-analyst\scripts")
ALPHA_SCRIPTS = Path(r"C:\Users\91771\.gemini\config\skills\mcx-alpha-execution\scripts")
for p in (ROOT_DIR, ANALYST_SCRIPTS, ALPHA_SCRIPTS):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import mcx_paper_trader as mp  # noqa: E402
import portfolio_render as pr  # noqa: E402
from commodity_scan import fetch_tradingview_futures  # noqa: E402
from position_sizer import MCX_RETAIL_CONTRACTS  # noqa: E402

REFRESH_LOCK = threading.Lock()


def safe_read_state() -> Dict[str, Any]:
    for _ in range(5):
        try:
            return json.loads(mp.STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            time.sleep(0.08)
    return mp.load_state(reset=False)


LIVE_HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MCX Live Paper Portfolio</title>
<style>
  :root { --bg:#0b1120; --card:#111827; --border:#1f2937; --text:#e2e8f0; --muted:#94a3b8; --green:#22c55e; --red:#ef4444; --blue:#38bdf8; }
  * { box-sizing:border-box; }
  body { margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; background:var(--bg); color:var(--text); }
  .wrap { max-width:1240px; margin:0 auto; padding:20px; }
  .topbar { display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; border-bottom:1px solid #1e293b; padding-bottom:14px; margin-bottom:18px; }
  .title { font-size:21px; font-weight:700; color:#f8fafc; display:flex; align-items:center; gap:10px; }
  .live-dot { width:10px; height:10px; border-radius:50%; background:var(--green); box-shadow:0 0 8px var(--green); animation:pulse 1.5s infinite; display:inline-block; }
  @keyframes pulse { 0%,100%{opacity:1;transform:scale(1)} 50%{opacity:.45;transform:scale(1.25)} }
  .sub { font-size:12.5px; color:var(--muted); margin-top:4px; }
  .controls { display:flex; align-items:center; gap:10px; flex-wrap:wrap; }
  .pill { background:#1e293b; color:var(--blue); padding:6px 12px; border-radius:999px; font-size:12px; font-weight:600; }
  .btn { background:#0ea5e9; color:#0b1120; border:none; padding:8px 15px; border-radius:8px; font-size:13px; font-weight:700; cursor:pointer; display:inline-flex; align-items:center; gap:6px; transition:all .15s; }
  .btn:hover { background:#38bdf8; transform:translateY(-1px); }
  .btn:disabled { opacity:0.6; cursor:wait; }
  .grid4 { display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:14px; margin-bottom:16px; }
  .card { background:var(--card); border:1px solid var(--border); border-radius:12px; padding:15px; }
  .kpi-label { font-size:11px; color:var(--muted); text-transform:uppercase; letter-spacing:0.05em; font-weight:700; }
  .big-num { font-size:24px; font-weight:700; margin:5px 0 3px; color:#f8fafc; }
  .pos { color:var(--green); }
  .neg { color:var(--red); }
  .flash-up { animation:flashUp .7s; }
  .flash-dn { animation:flashDn .7s; }
  @keyframes flashUp { 0%{background:rgba(34,197,94,.28)} 100%{background:transparent} }
  @keyframes flashDn { 0%{background:rgba(239,68,68,.28)} 100%{background:transparent} }
  .side { padding:2px 7px; border-radius:4px; font-size:10.5px; font-weight:700; }
  .s-long { background:#14532d; color:#86efac; }
  .s-short { background:#7f1d1d; color:#fca5a5; }
  .be-tag { background:#064e3b; color:#6ee7b7; padding:2px 6px; border-radius:4px; font-size:10px; font-weight:700; margin-left:6px; }
  .section-hdr { display:flex; justify-content:space-between; align-items:center; margin:18px 0 10px; }
  h2 { font-size:15.5px; margin:0; color:#f1f5f9; }
  table { width:100%; border-collapse:collapse; background:var(--card); border:1px solid var(--border); border-radius:10px; overflow:hidden; font-size:13px; }
  th, td { padding:10px 12px; text-align:left; border-bottom:1px solid #1e293b; }
  th { background:#0f172a; color:var(--muted); font-size:11px; text-transform:uppercase; letter-spacing:0.04em; }
  .bar-bg { width:135px; height:6px; background:#1e293b; border-radius:4px; position:relative; margin:4px 0; }
  .bar-dot { width:10px; height:10px; border-radius:50%; position:absolute; top:-2px; transform:translateX(-50%); border:1.5px solid #0b1120; }
  .pnl-box { display:inline-block; padding:5px 10px; border-radius:7px; font-weight:700; text-align:right; min-width:110px; }
  .pnl-pos { background:#052e16; border:1px solid #166534; color:var(--green); }
  .pnl-neg { background:#450a0a; border:1px solid #991b1b; color:var(--red); }
  ul.logs { margin:0; padding-left:18px; font-size:12.5px; color:#cbd5e1; line-height:1.6; max-height:240px; overflow-y:auto; }
  svg { width:100%; height:auto; display:block; }
</style>
</head>
<body>
<div class="wrap">
  <div class="topbar">
    <div>
      <div class="title"><span class="live-dot"></span> MCX Commodity Live Paper Portfolio <span class="pill">Intraday (Close 23:55 IST)</span></div>
      <div class="sub" id="metaLine">Connecting to live 2s feed...</div>
    </div>
    <div class="controls">
      <span class="pill" id="regimeBadge">REGIME</span>
      <span class="pill" id="countdownBadge">Live tick: 2s</span>
      <button class="btn" id="refreshBtn" onclick="forceRefresh()">🔄 Refresh Live Now</button>
    </div>
  </div>

  <div class="grid4" id="kpiRow"></div>
  <div class="card" style="margin-bottom:18px;" id="chartBox"></div>

  <div class="section-hdr">
    <h2 id="openHdr">Active Open Positions</h2>
    <span class="sub" id="openSummary"></span>
  </div>
  <table>
    <thead><tr><th>Contract &amp; Side</th><th>Lots &amp; Margin</th><th>Entry Price</th><th>Live Price</th><th>SL vs T1/T2</th><th>Unrealized P&amp;L</th></tr></thead>
    <tbody id="openBody"></tbody>
  </table>

  <div class="section-hdr"><h2 id="closedHdr">Closed Trades History</h2></div>
  <table>
    <thead><tr><th>Contract</th><th>Side &amp; Lots</th><th>Entry → Exit</th><th>Exit Reason</th><th>Fees</th><th>Net P&amp;L</th><th>Closed At</th></tr></thead>
    <tbody id="closedBody"></tbody>
  </table>

  <div class="section-hdr"><h2>Risk Manager &amp; Strategy Execution Log</h2></div>
  <div class="card"><ul class="logs" id="logList"></ul></div>
</div>

<script>
let prevPrices = {};
let timerSec = 2;

function fmtInr(v) {
  const n = Number(v || 0);
  const s = n < 0 ? '-' : '';
  return s + '₹' + Math.abs(n).toLocaleString('en-IN', {minimumFractionDigits:2, maximumFractionDigits:2});
}
function fmtSignedInr(v) {
  const n = Number(v || 0);
  if (n > 0) return '+₹' + n.toLocaleString('en-IN', {minimumFractionDigits:2, maximumFractionDigits:2});
  if (n < 0) return '-₹' + Math.abs(n).toLocaleString('en-IN', {minimumFractionDigits:2, maximumFractionDigits:2});
  return '₹0.00';
}
function fmtPct(v) {
  const n = Number(v || 0);
  return (n > 0 ? '+' : '') + n.toFixed(2) + '%';
}
function renderChart(hist) {
  if (!hist || hist.length === 0) return '';
  const pts = hist.length === 1 ? [hist[0], hist[0]] : hist.slice(-60);
  const vals = pts.map(p => p.equity);
  const w = 960, h = 190, pl = 70, pr = 24, pt = 28, pb = 22;
  let lo = Math.min(...vals, 100000) * 0.997, hi = Math.max(...vals, 100000) * 1.003;
  if (hi - lo < 400) { lo -= 200; hi += 200; }
  const xy = vals.map((v, i) => [
    pl + (i / Math.max(vals.length - 1, 1)) * (w - pl - pr),
    h - pb - ((v - lo) / (hi - lo)) * (h - pt - pb)
  ]);
  const linePts = xy.map(p => p[0].toFixed(1)+','+p[1].toFixed(1)).join(' ');
  const areaPts = `${xy[0][0].toFixed(1)},${h-pb} ${linePts} ${xy[xy.length-1][0].toFixed(1)},${h-pb}`;
  const baseY = h - pb - ((100000 - lo) / (hi - lo)) * (h - pt - pb);
  const last = vals[vals.length - 1];
  const col = last >= 100000 ? '#22c55e' : '#ef4444';
  const fill = last >= 100000 ? 'rgba(34,197,94,0.16)' : 'rgba(239,68,68,0.16)';
  return `<svg viewBox="0 0 ${w} ${h}">
    <text x="${pl}" y="17" fill="#e2e8f0" font-size="12" font-weight="700">MCX LIVE EQUITY CURVE | Current: ${fmtInr(last)} | Min: ${fmtInr(Math.min(...vals))} | Max: ${fmtInr(Math.max(...vals))}</text>
    <line x1="${pl}" y1="${baseY.toFixed(1)}" x2="${w-pr}" y2="${baseY.toFixed(1)}" stroke="#475569" stroke-dasharray="5 5"/>
    <text x="6" y="${(baseY+4).toFixed(1)}" fill="#94a3b8" font-size="10">₹1.00L</text>
    <polygon fill="${fill}" points="${areaPts}"/>
    <polyline fill="none" stroke="${col}" stroke-width="2.5" points="${linePts}"/>
    <circle cx="${xy[xy.length-1][0].toFixed(1)}" cy="${xy[xy.length-1][1].toFixed(1)}" r="4.5" fill="${col}"/>
  </svg>`;
}

function renderState(s) {
  const start = Number(s.starting_capital || 100000);
  const eq = Number(s.equity || start);
  const netPnl = eq - start;
  const netPct = start ? (netPnl / start * 100) : 0;
  const closed = s.closed_trades || [];
  const wins = Number(s.wins || 0), losses = Number(s.losses || 0);
  const wr = (wins + losses) ? (wins / (wins + losses) * 100) : 0;

  document.getElementById('regimeBadge').textContent = s.shock_mode ? '⚡ SHOCK MODE (0.9% Risk)' : 'NORMAL MODE (1.5% Risk)';
  document.getElementById('metaLine').textContent =
    `Updated: ${s.last_updated_ist} | ${s.macro_regime} | Browser: ${new Date().toLocaleTimeString()}`;

  const pnlCls = netPnl >= 0 ? 'pos' : 'neg';
  document.getElementById('kpiRow').innerHTML = `
    <div class="card"><div class="kpi-label">Total Equity</div><div class="big-num">${fmtInr(eq)}</div><div class="sub">Initial: ${fmtInr(start)}</div></div>
    <div class="card"><div class="kpi-label">Net Profit / Loss</div><div class="big-num ${pnlCls}">${fmtSignedInr(netPnl)}</div><div class="${pnlCls}">${fmtPct(netPct)} (Fees: ₹${Number(s.total_fees_inr||0).toFixed(0)})</div></div>
    <div class="card"><div class="kpi-label">Free Cash / Margin</div><div class="big-num">${fmtInr(s.cash_inr)}</div><div class="sub">Margin Locked: ${fmtInr(s.margin_used_inr)}</div></div>
    <div class="card"><div class="kpi-label">Win Rate &amp; Max DD</div><div class="big-num" style="color:#38bdf8">${wr.toFixed(1)}%</div><div class="sub">${wins}W / ${losses}L | Max DD: ${Number(s.max_drawdown_pct||0).toFixed(2)}%</div></div>
  `;

  document.getElementById('chartBox').innerHTML = renderChart(s.equity_history || []);

  const opens = s.open_trades || [];
  const totMargin = opens.reduce((a,t)=>a+Number(t.margin_locked_inr||0), 0);
  const totUpnl = opens.reduce((a,t)=>a+Number(t.unrealized_pnl_inr||0), 0);
  document.getElementById('openHdr').textContent = `Active Open Positions (${opens.length})`;
  document.getElementById('openSummary').innerHTML = `Margin: <b>${fmtInr(totMargin)}</b> | Open P&amp;L: <b class="${totUpnl>=0?'pos':'neg'}">${fmtSignedInr(totUpnl)}</b>`;

  document.getElementById('openBody').innerHTML = opens.length ? opens.map(t => {
    const cur = Number(t.live_inr || t.entry_inr);
    const prev = prevPrices[t.id];
    let flash = '';
    if (prev !== undefined && cur !== prev) {
      const favorable = (t.side === 'SHORT') ? (cur < prev) : (cur > prev);
      flash = favorable ? 'flash-up' : 'flash-dn';
    }
    prevPrices[t.id] = cur;
    const upnl = Number(t.unrealized_pnl_inr || 0);
    const upct = t.margin_locked_inr ? (upnl / t.margin_locked_inr * 100) : 0;
    const sl = Number(t.sl_inr), t1 = Number(t.t1_inr), t2 = Number(t.t2_inr);
    let prog = 0.5;
    if (t.side === 'SHORT') prog = (sl - t1) > 0 ? (sl - cur) / (sl - t1) : 0.5;
    else prog = (t1 - sl) > 0 ? (cur - sl) / (t1 - sl) : 0.5;
    prog = Math.max(4, Math.min(96, prog * 100));
    const dotCol = upnl >= 0 ? '#22c55e' : '#ef4444';
    const beBadge = t.breakeven_armed ? `<span class="be-tag">BE ARMED</span>` : '';
    return `<tr class="${flash}">
      <td><b>${t.contract}</b> <span class="side s-${t.side.toLowerCase()}">${t.side}</span>${beBadge}<br><small style="color:#64748b">${t.commodity} • ${t.opened_at_ist||''}</small></td>
      <td><b>x${t.lots_open} lots</b><br><small style="color:#94a3b8">${fmtInr(t.margin_locked_inr)}</small></td>
      <td>₹${Number(t.entry_inr).toLocaleString('en-IN',{minimumFractionDigits:2})}</td>
      <td><b>₹${cur.toLocaleString('en-IN',{minimumFractionDigits:2})}</b></td>
      <td>
        <div class="bar-bg"><div class="bar-dot" style="left:${prog}%;background:${dotCol}"></div></div>
        <small style="color:#fca5a5">SL ₹${sl.toLocaleString('en-IN')}</small> · <small style="color:#86efac">T1 ₹${t1.toLocaleString('en-IN')}</small>
      </td>
      <td><span class="pnl-box ${upnl>=0?'pnl-pos':'pnl-neg'}">${fmtSignedInr(upnl)}<br><small>${fmtPct(upct)} on margin</small></span></td>
    </tr>`;
  }).join('') : `<tr><td colspan="6" style="text-align:center;color:#64748b;padding:18px;">0 Open Positions — Capital safely protected in cash.</td></tr>`;

  document.getElementById('closedHdr').textContent = `Closed Trades History (${closed.length})`;
  document.getElementById('closedBody').innerHTML = closed.length ? [...closed].reverse().slice(0,25).map(t => {
    const rp = Number(t.net_pnl_inr||0);
    return `<tr>
      <td><b>${t.contract}</b></td>
      <td>${t.side} x${t.lots}</td>
      <td>₹${Number(t.entry_inr).toLocaleString('en-IN')} → ₹${Number(t.exit_inr).toLocaleString('en-IN')}</td>
      <td>${t.exit_reason||'-'}</td>
      <td>₹${Number(t.fees_inr||0).toFixed(0)}</td>
      <td class="${rp>=0?'pos':'neg'}"><b>${fmtSignedInr(rp)}</b></td>
      <td><small>${t.closed_at_ist||'-'}</small></td>
    </tr>`;
  }).join('') : `<tr><td colspan="7" style="text-align:center;color:#64748b;padding:14px;">No closed trades yet today.</td></tr>`;

  document.getElementById('logList').innerHTML = [...(s.decision_logs||[])].reverse().slice(0,25).map(l =>
    `<li><b>[${l.time_ist}]</b> ${l.message}</li>`
  ).join('');
}

async function pollState() {
  try {
    const r = await fetch('/api/state?_=' + Date.now(), {cache:'no-store'});
    if (r.ok) renderState(await r.json());
  } catch (e) {}
}

async function forceRefresh() {
  const btn = document.getElementById('refreshBtn');
  btn.disabled = true;
  btn.textContent = '⏳ Refreshing...';
  try {
    const r = await fetch('/api/refresh', {method:'POST'});
    if (r.ok) renderState(await r.json());
  } finally {
    btn.disabled = false;
    btn.textContent = '🔄 Refresh Live Now';
    timerSec = 2;
  }
}

pollState();
setInterval(() => {
  timerSec--;
  if (timerSec <= 0) {
    timerSec = 2;
    pollState();
  }
  document.getElementById('countdownBadge').textContent = `Live tick: ${timerSec}s`;
}, 1000);
</script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        return

    def send_json(self, obj: Any, code: int = 200) -> None:
        raw = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            raw = LIVE_HTML.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return
        if path == "/api/state":
            self.send_json(safe_read_state())
            return
        self.send_response(404)
        self.end_headers()

    def do_POST(self) -> None:
        path = self.path.split("?")[0]
        if path == "/api/refresh":
            with REFRESH_LOCK:
                state = safe_read_state()
                tv_syms = [MCX_RETAIL_CONTRACTS[c]["tv_symbol"] for c in mp.ALLOWED_COMMODITIES.values()]
                tv = fetch_tradingview_futures(tv_syms)
                live = {s: float(d["close"]) for s, d in tv.items() if isinstance(d, dict) and d.get("close")}
                if live:
                    mp.mark_to_market_and_manage(state, live, mp.now_ist())
                    mp.save_state(state)
                    pr.render_all(state, mp.REPORTS_DIR)
            self.send_json(state)
            return
        self.send_response(404)
        self.end_headers()


def main() -> int:
    server = ThreadingHTTPServer(("127.0.0.1", 8766), Handler)
    print("MCX Live Paper Portfolio listening on http://127.0.0.1:8766", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
