# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-09 16:24 IST` | **Macro Regime:** `NORMAL | VIX +5.13% | DXY +0.04% | USDINR ₹92.52`
- **Portfolio Value:** `₹1,00,000.00` → **`₹101,063.24`** (🟢 **Net P&L:** `+₹1,063.24` / `+1.06%` | **Fees Paid:** `₹1,080.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹101,063.24 | Net P&L: +₹1,063.24 (+1.06%) | Cash: ₹36,705.43 | Margin: ₹64,636.81
- OPEN [NATGASMINI] LONG x1 | Entry ₹333.80 -> Live ₹333.30 | P&L: -₹125.00
+ OPEN [CRUDEOILM] SHORT x1 | Entry ₹7,611.00 -> Live ₹7,606.00 | P&L: +₹50.00
- OPEN [GOLDPETAL] LONG x12 | Entry ₹12,960.00 -> Live ₹12,943.00 | P&L: -₹204.00
```

## Active Open Positions (3)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **NATGASMINI** (`NATURALGAS`) | LONG (x1) | ₹20,856.25 | ₹333.80 | **₹333.30** | ₹330.19 | ₹339.22 / ₹343.91 | 🔴 **-₹125.00** |
| **CRUDEOILM** (`CRUDEOIL`) | SHORT (x1) | ₹25,119.60 | ₹7,611.00 | **₹7,606.00** | ₹7,676.06 | ₹7,513.41 / ₹7,428.83 | 🟢 **+₹50.00** |
| **GOLDPETAL** (`GOLD`) | LONG (x12) | ₹18,660.96 | ₹12,960.00 | **₹12,943.00** | ₹12,876.33 | ₹13,085.50 / ₹13,194.28 | 🔴 **-₹204.00** |

## Recent Closed Trades (9)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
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
- **[2026-12-09 15:46 IST]** OPENED [GOLDPETAL] LONG x12 @ ₹12,959.00 | Margin ₹18,661 | SL ₹12,876.33 | T1 ₹13,085.50 | T2 ₹13,194.28
- **[2026-12-09 15:43 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 55.8, 15m RSI 60.7).
- **[2026-12-09 15:37 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 55.4, 15m RSI 60.0).
- **[2026-12-09 15:34 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 55.7, 15m RSI 60.6).
- **[2026-12-09 15:31 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 55.2, 15m RSI 59.7).
- **[2026-12-09 15:28 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 58.8).
- **[2026-12-09 15:22 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 59.7).
- **[2026-12-09 15:18 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 59.5).
- **[2026-12-09 15:15 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 59.1).
- **[2026-12-09 15:12 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 57.7).
- **[2026-12-09 15:09 IST]** OPENED [CRUDEOILM] SHORT x1 @ ₹7,612.00 | Margin ₹25,120 | SL ₹7,676.06 | T1 ₹7,513.41 | T2 ₹7,428.83
- **[2026-12-09 15:06 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 57.5).
- **[2026-12-09 15:06 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.0, 15m RSI 51.1).
- **[2026-12-09 15:03 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 59.9).
- **[2026-12-09 15:03 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.0, 15m RSI 51.1).
- **[2026-12-09 15:00 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 61.5).
- **[2026-12-09 15:00 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.0, 15m RSI 50.8).
- **[2026-12-09 14:57 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 61.3).
- **[2026-12-09 14:57 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.0, 15m RSI 49.0).
- **[2026-12-09 14:54 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 61.3).
