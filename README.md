# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-09 21:09 IST` | **Macro Regime:** `NORMAL | VIX -3.25% | DXY -0.14% | USDINR ₹92.43`
- **Portfolio Value:** `₹1,00,000.00` → **`₹99,829.24`** (🔴 **Net P&L:** `-₹170.76` / `-0.17%` | **Fees Paid:** `₹1,630.00`)

## Live Green/Red P&L Ticker
```diff
- EQUITY  | ₹99,829.24 | Net P&L: -₹170.76 (-0.17%) | Cash: ₹48,881.93 | Margin: ₹50,613.31
+ OPEN [GOLDPETAL] LONG x19 | Entry ₹13,003.00 -> Live ₹13,014.00 | P&L: +₹209.00
+ OPEN [NATGASMINI] LONG x1 | Entry ₹335.60 -> Live ₹336.10 | P&L: +₹125.00
```

## Active Open Positions (2)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **GOLDPETAL** (`GOLD`) | LONG (x19) | ₹29,644.56 | ₹13,003.00 | **₹13,014.00** | ₹12,926.02 | ₹13,118.47 / ₹13,218.54 | 🟢 **+₹209.00** |
| **NATGASMINI** (`NATURALGAS`) | LONG (x1) | ₹20,968.75 | ₹335.60 | **₹336.10** | ₹331.19 | ₹342.22 / ₹347.95 | 🟢 **+₹125.00** |

## Recent Closed Trades (13)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **NATGASMINI** | LONG x1 | ₹336.10 → ₹337.30 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🟢 **+₹220.00** | 2026-12-09 20:56 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,611.00 → ₹7,677.00 | STOP_LOSS | ₹90.00 | 🔴 **-₹750.00** | 2026-12-09 19:15 IST |
| **GOLDPETAL** | LONG x12 | ₹12,960.00 → ₹12,959.00 | BREAKEVEN_TRAIL_STOP | ₹300.00 | 🔴 **-₹312.00** | 2026-12-09 19:12 IST |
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
- **[2026-12-09 21:06 IST]** OPENED [NATGASMINI] LONG x1 @ ₹335.50 | Margin ₹20,969 | SL ₹331.19 | T1 ₹342.22 | T2 ₹347.95
- **[2026-12-09 21:06 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.5, 15m RSI 60.7).
- **[2026-12-09 21:03 IST]** SKIPPED [NATGASMINI]: Extended above 15m EMA20 (+1.01%) — waiting pullback.
- **[2026-12-09 21:03 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.5, 15m RSI 60.7).
- **[2026-12-09 21:00 IST]** SKIPPED [NATGASMINI]: Extended above 15m EMA20 (+1.09%) — waiting pullback.
- **[2026-12-09 21:00 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.5, 15m RSI 60.7).
- **[2026-12-09 20:57 IST]** SKIPPED [NATGASMINI]: Extended above 15m EMA20 (+1.37%) — waiting pullback.
- **[2026-12-09 20:57 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.5, 15m RSI 66.0).
- **[2026-12-09 20:56 IST]** CLOSED [NATGASMINI] LONG x1 (BREAKEVEN_TRAIL_STOP) | Entry ₹336.10 -> Exit ₹337.30 | Net P&L: +₹220.00
- **[2026-12-09 20:54 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.5, 15m RSI 66.0).
- **[2026-12-09 20:51 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.5, 15m RSI 66.2).
- **[2026-12-09 20:48 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.5, 15m RSI 67.0).
- **[2026-12-09 20:45 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.5, 15m RSI 65.8).
- **[2026-12-09 20:42 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.5, 15m RSI 64.8).
- **[2026-12-09 20:36 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.9, 15m RSI 65.9).
- **[2026-12-09 20:33 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 63.3, 15m RSI 67.3).
- **[2026-12-09 20:30 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 62.1, 15m RSI 63.5).
- **[2026-12-09 20:27 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 59.9, 15m RSI 68.4).
- **[2026-12-09 20:20 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 59.9, 15m RSI 70.2).
- **[2026-12-09 20:17 IST]** OPENED [GOLDPETAL] LONG x19 @ ₹13,002.00 | Margin ₹29,645 | SL ₹12,926.02 | T1 ₹13,118.47 | T2 ₹13,218.54
