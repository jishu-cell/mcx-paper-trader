# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-07 19:38 IST` | **Macro Regime:** `NORMAL | VIX +5.40% | DXY -0.25% | USDINR ₹92.72`
- **Portfolio Value:** `₹1,00,000.00` → **`₹98,681.54`** (🔴 **Net P&L:** `-₹1,318.46` / `-1.32%` | **Fees Paid:** `₹355.00`)

## Live Green/Red P&L Ticker
```diff
- EQUITY  | ₹98,681.54 | Net P&L: -₹1,318.46 (-1.32%) | Cash: ₹39,970.14 | Margin: ₹58,946.40
- OPEN [GOLDPETAL] LONG x5 | Entry ₹12,983.00 -> Live ₹12,956.00 | P&L: -₹135.00
- OPEN [CRUDEOILM] SHORT x2 | Entry ₹7,751.00 -> Live ₹7,756.00 | P&L: -₹100.00
```

## Active Open Positions (2)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **GOLDPETAL** (`GOLD`) | LONG (x5) | ₹7,789.80 | ₹12,983.00 | **₹12,956.00** | ₹12,833.69 | ₹13,206.97 / ₹13,401.07 | 🔴 **-₹135.00** |
| **CRUDEOILM** (`CRUDEOIL`) | SHORT (x2) | ₹51,156.60 | ₹7,751.00 | **₹7,756.00** | ₹7,818.51 | ₹7,649.73 / ₹7,561.97 | 🔴 **-₹100.00** |

## Recent Closed Trades (2)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹103.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹979.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-07 19:37 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 38.6, 15m RSI 51.6).
- **[2026-12-07 19:34 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 37.7, 15m RSI 50.0).
- **[2026-12-07 19:31 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 35.1, 15m RSI 43.7).
- **[2026-12-07 19:28 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.6, 15m RSI 42.2).
- **[2026-12-07 19:25 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 35.5, 15m RSI 44.8).
- **[2026-12-07 19:21 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 37.8, 15m RSI 50.5).
- **[2026-12-07 19:18 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 36.7, 15m RSI 48.1).
- **[2026-12-07 19:18 IST]** OPENED [CRUDEOILM] SHORT x2 @ ₹7,751.00 | Margin ₹51,157 | SL ₹7,818.51 | T1 ₹7,649.73 | T2 ₹7,561.97
- **[2026-12-07 19:15 IST]** WAIT (EVENT BLACKOUT): High-impact US macro / NFP window (18:45-19:15 IST) — waiting for spike to settle.
- **[2026-12-07 19:02 IST]** CLOSED [CRUDEOILM] SHORT x2 (BREAKEVEN_TRAIL_STOP) | Entry ₹7,772.00 -> Exit ₹7,768.18 | Net P&L: -₹103.60
- **[2026-12-07 19:00 IST]** WAIT (EVENT BLACKOUT): High-impact US macro / NFP window (18:45-19:15 IST) — waiting for spike to settle.
- **[2026-12-07 18:44 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 41.0, 15m RSI 55.9).
- **[2026-12-07 18:41 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 37.2, 15m RSI 47.9).
- **[2026-12-07 18:38 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 36.1, 15m RSI 47.5).
- **[2026-12-07 18:35 IST]** PRE-EVENT SHIELD [CRUDEOILM] profit >= +0.20R ahead of US macro spike -> SL locked at Breakeven ₹7,772.00
- **[2026-12-07 18:34 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 33.4, 15m RSI 39.7).
- **[2026-12-07 18:31 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 32.9, 15m RSI 38.2).
- **[2026-12-07 18:28 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 33.4, 15m RSI 39.7).
- **[2026-12-07 18:25 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 33.8, 15m RSI 41.1).
- **[2026-12-07 18:22 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 32.9, 15m RSI 38.3).
