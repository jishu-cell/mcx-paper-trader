# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-09 19:10 IST` | **Macro Regime:** `NORMAL | VIX +0.78% | DXY -0.10% | USDINR ₹92.43`
- **Portfolio Value:** `₹1,00,000.00` → **`₹99,927.24`** (🔴 **Net P&L:** `-₹72.76` / `-0.07%` | **Fees Paid:** `₹1,160.00`)

## Live Green/Red P&L Ticker
```diff
- EQUITY  | ₹99,927.24 | Net P&L: -₹72.76 (-0.07%) | Cash: ₹56,556.68 | Margin: ₹43,780.56
- OPEN [CRUDEOILM] SHORT x1 | Entry ₹7,611.00 -> Live ₹7,664.00 | P&L: -₹530.00
+ OPEN [GOLDPETAL] LONG x12 | Entry ₹12,960.00 -> Live ₹12,970.00 | P&L: +₹120.00
```

## Active Open Positions (2)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **CRUDEOILM** (`CRUDEOIL`) | SHORT (x1) | ₹25,119.60 | ₹7,611.00 | **₹7,664.00** | ₹7,676.06 | ₹7,513.41 / ₹7,428.83 | 🔴 **-₹530.00** |
| **GOLDPETAL** (`GOLD`) | LONG (x12) | ₹18,660.96 | ₹12,960.00 | **₹12,970.00** | ₹12,960.00 | ₹13,085.50 / ₹13,194.28 | 🟢 **+₹120.00** |

## Recent Closed Trades (10)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **NATGASMINI** | LONG x1 | ₹333.80 → ₹330.10 | STOP_LOSS | ₹80.00 | 🔴 **-₹1,005.00** | 2026-12-09 17:00 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,604.00 → ₹7,665.00 | STOP_LOSS | ₹180.00 | 🔴 **-₹1,400.00** | 2026-12-09 13:11 IST |
| **NATGASMINI** | LONG x1 | ₹333.60 → ₹336.00 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🟢 **+₹520.00** | 2026-12-08 23:34 IST |
| **NATGASMINI** | LONG x1 | ₹332.00 → ₹331.90 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🔴 **-₹105.00** | 2026-12-08 18:52 IST |
| **NATGASMINI** | LONG x1 | ₹327.70 → ₹335.50 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🟢 **+₹1,870.00** | 2026-12-08 17:00 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,638.00 | EOD_2340_SQUARE_OFF | ₹90.00 | 🟢 **+₹1,030.00** | 2026-12-07 23:40 IST |
| **GOLDPETAL** | LONG x5 | ₹12,983.00 → ₹12,934.00 | EOD_2340_SQUARE_OFF | ₹125.00 | 🔴 **-₹375.00** | 2026-12-07 23:40 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,649.73 | T1_PARTIAL_1.5R | ₹90.00 | 🟢 **+₹912.70** | 2026-12-07 22:07 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹123.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹986.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-09 19:10 IST]** WAIT (EVENT BLACKOUT): High-impact US macro / NFP window (18:45-19:15 IST) — waiting for spike to settle.
- **[2026-12-09 19:07 IST]** PRE-EVENT SHIELD [GOLDPETAL] profit >= +0.20R ahead of US macro spike -> SL locked at Breakeven ₹12,960.00
- **[2026-12-09 19:07 IST]** WAIT (EVENT BLACKOUT): High-impact US macro / NFP window (18:45-19:15 IST) — waiting for spike to settle.
- **[2026-12-09 18:42 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 47.6, 15m RSI 49.5).
- **[2026-12-09 18:36 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 43.5).
- **[2026-12-09 18:33 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.2, 15m RSI 43.0).
- **[2026-12-09 18:30 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.0, 15m RSI 42.6).
- **[2026-12-09 18:26 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 43.0).
- **[2026-12-09 18:23 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 43.5).
- **[2026-12-09 18:20 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 44.0).
- **[2026-12-09 18:17 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 41.5).
- **[2026-12-09 18:14 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 34.7).
- **[2026-12-09 18:08 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 35.3).
- **[2026-12-09 18:05 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 32.9).
- **[2026-12-09 18:02 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 32.6).
- **[2026-12-09 17:59 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 34.1).
- **[2026-12-09 17:53 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 33.8).
- **[2026-12-09 17:49 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 36.6).
- **[2026-12-09 17:46 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 38.0).
- **[2026-12-09 17:43 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.5, 15m RSI 39.8).
