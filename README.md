# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-07 15:47 IST` | **Macro Regime:** `NORMAL | VIX +0.97% | DXY -0.17% | USDINR ₹92.72`
- **Portfolio Value:** `₹1,00,000.00` → **`₹98,990.14`** (🔴 **Net P&L:** `-₹1,009.86` / `-1.01%` | **Fees Paid:** `₹175.00`)

## Live Green/Red P&L Ticker
```diff
- EQUITY  | ₹98,990.14 | Net P&L: -₹1,009.86 (-1.01%) | Cash: ₹39,935.14 | Margin: ₹59,085.00
+ OPEN [GOLDPETAL] LONG x5 | Entry ₹12,983.00 -> Live ₹13,045.00 | P&L: +₹310.00
- OPEN [CRUDEOILM] SHORT x2 | Entry ₹7,772.00 -> Live ₹7,789.00 | P&L: -₹340.00
```

## Active Open Positions (2)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **GOLDPETAL** (`GOLD`) | LONG (x5) | ₹7,789.80 | ₹12,983.00 | **₹13,045.00** | ₹12,833.69 | ₹13,206.97 / ₹13,401.07 | 🟢 **+₹310.00** |
| **CRUDEOILM** (`CRUDEOIL`) | SHORT (x2) | ₹51,295.20 | ₹7,772.00 | **₹7,789.00** | ₹7,834.65 | ₹7,678.02 / ₹7,596.58 | 🔴 **-₹340.00** |

## Recent Closed Trades (1)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹979.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-07 15:45 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.2, 15m RSI 38.5).
- **[2026-12-07 15:42 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.3, 15m RSI 38.9).
- **[2026-12-07 15:39 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.5, 15m RSI 39.4).
- **[2026-12-07 15:36 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.4, 15m RSI 39.0).
- **[2026-12-07 15:30 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.6, 15m RSI 39.8).
- **[2026-12-07 15:27 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.8, 15m RSI 40.5).
- **[2026-12-07 15:24 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 35.0, 15m RSI 40.8).
- **[2026-12-07 15:21 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 35.1, 15m RSI 40.8).
- **[2026-12-07 15:18 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 35.0, 15m RSI 41.0).
- **[2026-12-07 15:14 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.5, 15m RSI 38.8).
- **[2026-12-07 15:11 IST]** OPENED [CRUDEOILM] SHORT x2 @ ₹7,772.00 | Margin ₹51,295 | SL ₹7,834.65 | T1 ₹7,678.02 | T2 ₹7,596.58
- **[2026-12-07 15:08 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.5, 15m RSI 38.8).
- **[2026-12-07 15:08 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.1, 15m RSI 40.4).
- **[2026-12-07 15:05 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.8, 15m RSI 39.8).
- **[2026-12-07 15:05 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.3, 15m RSI 42.2).
- **[2026-12-07 15:02 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.2, 15m RSI 38.0).
- **[2026-12-07 15:02 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.6, 15m RSI 42.8).
- **[2026-12-07 14:59 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.3, 15m RSI 38.4).
- **[2026-12-07 14:59 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.8, 15m RSI 46.5).
- **[2026-12-07 14:56 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.3, 15m RSI 38.4).
