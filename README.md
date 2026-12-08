# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-08 21:50 IST` | **Macro Regime:** `NORMAL | VIX +0.77% | DXY +0.07% | USDINR ₹92.53`
- **Portfolio Value:** `₹1,00,000.00` → **`₹103,072.24`** (🟢 **Net P&L:** `+₹3,072.24` / `+3.07%` | **Fees Paid:** `₹820.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹103,072.24 | Net P&L: +₹3,072.24 (+3.07%) | Cash: ₹81,378.49 | Margin: ₹20,843.75
+ OPEN [NATGASMINI] LONG x1 | Entry ₹333.60 -> Live ₹337.00 | P&L: +₹850.00
```

## Active Open Positions (1)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **NATGASMINI** (`NATURALGAS`) | LONG (x1) | ₹20,843.75 | ₹333.60 | **₹337.00** | ₹329.77 | ₹339.35 / ₹344.32 | 🟢 **+₹850.00** |

## Recent Closed Trades (7)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **NATGASMINI** | LONG x1 | ₹332.00 → ₹331.90 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🔴 **-₹105.00** | 2026-12-08 18:52 IST |
| **NATGASMINI** | LONG x1 | ₹327.70 → ₹335.50 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🟢 **+₹1,870.00** | 2026-12-08 17:00 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,638.00 | EOD_2340_SQUARE_OFF | ₹90.00 | 🟢 **+₹1,030.00** | 2026-12-07 23:40 IST |
| **GOLDPETAL** | LONG x5 | ₹12,983.00 → ₹12,934.00 | EOD_2340_SQUARE_OFF | ₹125.00 | 🔴 **-₹375.00** | 2026-12-07 23:40 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,649.73 | T1_PARTIAL_1.5R | ₹90.00 | 🟢 **+₹912.70** | 2026-12-07 22:07 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹123.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹986.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-08 21:47 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 48.7).
- **[2026-12-08 21:47 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 42.6).
- **[2026-12-08 21:44 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 48.4).
- **[2026-12-08 21:44 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 37.8).
- **[2026-12-08 21:41 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 48.4).
- **[2026-12-08 21:41 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 37.8).
- **[2026-12-08 21:38 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.8, 15m RSI 50.4).
- **[2026-12-08 21:38 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 40.6, 15m RSI 39.3).
- **[2026-12-08 21:35 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.6, 15m RSI 49.9).
- **[2026-12-08 21:35 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 41.6, 15m RSI 41.0).
- **[2026-12-08 21:32 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.2, 15m RSI 49.2).
- **[2026-12-08 21:32 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 42.4, 15m RSI 42.4).
- **[2026-12-08 21:29 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 55.8, 15m RSI 53.2).
- **[2026-12-08 21:29 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.0, 15m RSI 41.8).
- **[2026-12-08 21:26 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 55.8, 15m RSI 53.2).
- **[2026-12-08 21:26 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.0, 15m RSI 41.8).
- **[2026-12-08 21:23 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 55.8, 15m RSI 53.0).
- **[2026-12-08 21:23 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.0, 15m RSI 41.1).
- **[2026-12-08 21:21 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 55.8, 15m RSI 45.2).
- **[2026-12-08 21:21 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.0, 15m RSI 40.7).
