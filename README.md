# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-08 23:04 IST` | **Macro Regime:** `NORMAL | VIX -3.57% | DXY +0.06% | USDINR ₹92.53`
- **Portfolio Value:** `₹1,00,000.00` → **`₹103,647.24`** (🟢 **Net P&L:** `+₹3,647.24` / `+3.65%` | **Fees Paid:** `₹820.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹103,647.24 | Net P&L: +₹3,647.24 (+3.65%) | Cash: ₹81,378.49 | Margin: ₹20,843.75
+ OPEN [NATGASMINI] LONG x1 | Entry ₹333.60 -> Live ₹339.30 | P&L: +₹1,425.00
```

## Active Open Positions (1)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **NATGASMINI** (`NATURALGAS`) | LONG (x1) | ₹20,843.75 | ₹333.60 | **₹339.30** | ₹336.14 | ₹339.35 / ₹344.32 | 🟢 **+₹1,425.00** |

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
- **[2026-12-08 23:02 IST]** NO NEW ENTRY: Past 22:30 IST cutoff (avoiding late-session illiquidity before 23:40 square-off).
- **[2026-12-08 22:38 IST]** TRAIL ARMED [NATGASMINI] reached T1 ₹339.35 -> SL moved to Breakeven ₹333.60
- **[2026-12-08 22:37 IST]** NO NEW ENTRY: Past 22:30 IST cutoff (avoiding late-session illiquidity before 23:40 square-off).
- **[2026-12-08 22:28 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 46.3).
- **[2026-12-08 22:28 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 48.3).
- **[2026-12-08 22:25 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 46.3).
- **[2026-12-08 22:25 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 48.3).
- **[2026-12-08 22:22 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 47.4).
- **[2026-12-08 22:22 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 45.1).
- **[2026-12-08 22:19 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 49.4).
- **[2026-12-08 22:19 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 42.0).
- **[2026-12-08 22:15 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 48.9).
- **[2026-12-08 22:15 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 39.8).
- **[2026-12-08 22:12 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 51.5).
- **[2026-12-08 22:12 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 42.0).
- **[2026-12-08 22:09 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 51.5).
- **[2026-12-08 22:09 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 42.0).
- **[2026-12-08 22:06 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 53.5).
- **[2026-12-08 22:06 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.6, 15m RSI 39.4).
- **[2026-12-08 22:03 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.7, 15m RSI 53.2).
