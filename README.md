# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-08 18:50 IST` | **Macro Regime:** `NORMAL | VIX -4.39% | DXY +0.21% | USDINR ₹92.53`
- **Portfolio Value:** `₹1,00,000.00` → **`₹102,602.24`** (🟢 **Net P&L:** `+₹2,602.24` / `+2.60%` | **Fees Paid:** `₹740.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹102,602.24 | Net P&L: +₹2,602.24 (+2.60%) | Cash: ₹81,583.49 | Margin: ₹20,743.75
+ OPEN [NATGASMINI] LONG x1 | Entry ₹332.00 -> Live ₹333.10 | P&L: +₹275.00
```

## Active Open Positions (1)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **NATGASMINI** (`NATURALGAS`) | LONG (x1) | ₹20,743.75 | ₹332.00 | **₹333.10** | ₹332.00 | ₹337.67 / ₹342.58 | 🟢 **+₹275.00** |

## Recent Closed Trades (6)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **NATGASMINI** | LONG x1 | ₹327.70 → ₹335.50 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🟢 **+₹1,870.00** | 2026-12-08 17:00 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,638.00 | EOD_2340_SQUARE_OFF | ₹90.00 | 🟢 **+₹1,030.00** | 2026-12-07 23:40 IST |
| **GOLDPETAL** | LONG x5 | ₹12,983.00 → ₹12,934.00 | EOD_2340_SQUARE_OFF | ₹125.00 | 🔴 **-₹375.00** | 2026-12-07 23:40 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,649.73 | T1_PARTIAL_1.5R | ₹90.00 | 🟢 **+₹912.70** | 2026-12-07 22:07 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹123.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹986.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-08 18:49 IST]** WAIT (EVENT BLACKOUT): High-impact US macro / NFP window (18:45-19:15 IST) — waiting for spike to settle.
- **[2026-12-08 18:43 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 49.9, 15m RSI 42.1).
- **[2026-12-08 18:43 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.8, 15m RSI 64.4).
- **[2026-12-08 18:40 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 49.9, 15m RSI 42.1).
- **[2026-12-08 18:40 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.8, 15m RSI 64.4).
- **[2026-12-08 18:37 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.1, 15m RSI 42.6).
- **[2026-12-08 18:37 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.4, 15m RSI 63.8).
- **[2026-12-08 18:35 IST]** PRE-EVENT SHIELD [NATGASMINI] profit >= +0.20R ahead of US macro spike -> SL locked at Breakeven ₹332.00
- **[2026-12-08 18:34 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 49.3, 15m RSI 40.2).
- **[2026-12-08 18:34 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.0, 15m RSI 63.2).
- **[2026-12-08 18:31 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 47.9, 15m RSI 36.4).
- **[2026-12-08 18:31 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.7, 15m RSI 62.6).
- **[2026-12-08 18:27 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.9, 15m RSI 38.8).
- **[2026-12-08 18:27 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 63.0).
- **[2026-12-08 18:24 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.9, 15m RSI 38.8).
- **[2026-12-08 18:24 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 63.0).
- **[2026-12-08 18:21 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.9, 15m RSI 39.1).
- **[2026-12-08 18:21 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 62.5).
- **[2026-12-08 18:18 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.9, 15m RSI 39.7).
- **[2026-12-08 18:18 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 61.3).
