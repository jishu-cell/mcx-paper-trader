# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-07 18:58 IST` | **Macro Regime:** `NORMAL | VIX +4.80% | DXY -0.24% | USDINR ₹92.72`
- **Portfolio Value:** `₹1,00,000.00` → **`₹99,420.14`** (🔴 **Net P&L:** `-₹579.86` / `-0.58%` | **Fees Paid:** `₹175.00`)

## Live Green/Red P&L Ticker
```diff
- EQUITY  | ₹99,420.14 | Net P&L: -₹579.86 (-0.58%) | Cash: ₹39,935.14 | Margin: ₹59,085.00
- OPEN [GOLDPETAL] LONG x5 | Entry ₹12,983.00 -> Live ₹12,967.00 | P&L: -₹80.00
+ OPEN [CRUDEOILM] SHORT x2 | Entry ₹7,772.00 -> Live ₹7,748.00 | P&L: +₹480.00
```

## Active Open Positions (2)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **GOLDPETAL** (`GOLD`) | LONG (x5) | ₹7,789.80 | ₹12,983.00 | **₹12,967.00** | ₹12,833.69 | ₹13,206.97 / ₹13,401.07 | 🔴 **-₹80.00** |
| **CRUDEOILM** (`CRUDEOIL`) | SHORT (x2) | ₹51,295.20 | ₹7,772.00 | **₹7,748.00** | ₹7,768.18 | ₹7,678.02 / ₹7,596.58 | 🟢 **+₹480.00** |

## Recent Closed Trades (1)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹979.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-07 18:56 IST]** WAIT (EVENT BLACKOUT): High-impact US macro / NFP window (18:45-19:15 IST) — waiting for spike to settle.
- **[2026-12-07 18:44 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 41.0, 15m RSI 55.9).
- **[2026-12-07 18:41 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 37.2, 15m RSI 47.9).
- **[2026-12-07 18:38 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 36.1, 15m RSI 47.5).
- **[2026-12-07 18:35 IST]** PRE-EVENT SHIELD [CRUDEOILM] profit >= +0.20R ahead of US macro spike -> SL locked at Breakeven ₹7,772.00
- **[2026-12-07 18:34 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 33.4, 15m RSI 39.7).
- **[2026-12-07 18:31 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 32.9, 15m RSI 38.2).
- **[2026-12-07 18:28 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 33.4, 15m RSI 39.7).
- **[2026-12-07 18:25 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 33.8, 15m RSI 41.1).
- **[2026-12-07 18:22 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 32.9, 15m RSI 38.3).
- **[2026-12-07 18:19 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.1, 15m RSI 41.9).
- **[2026-12-07 18:16 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 33.7, 15m RSI 40.7).
- **[2026-12-07 18:13 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 33.8, 15m RSI 40.6).
- **[2026-12-07 18:10 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.9, 15m RSI 43.1).
- **[2026-12-07 18:07 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 34.1, 15m RSI 41.1).
- **[2026-12-07 18:04 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 35.4, 15m RSI 44.4).
- **[2026-12-07 18:00 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 33.2, 15m RSI 37.9).
- **[2026-12-07 17:57 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 32.9, 15m RSI 36.9).
- **[2026-12-07 17:54 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 33.8, 15m RSI 39.5).
- **[2026-12-07 17:51 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 35.2, 15m RSI 43.2).
