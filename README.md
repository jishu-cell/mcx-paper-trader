# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-08 15:40 IST` | **Macro Regime:** `NORMAL | VIX -4.73% | DXY +0.19% | USDINR ₹92.53`
- **Portfolio Value:** `₹1,00,000.00` → **`₹102,232.24`** (🟢 **Net P&L:** `+₹2,232.24` / `+2.23%` | **Fees Paid:** `₹660.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹102,232.24 | Net P&L: +₹2,232.24 (+2.23%) | Cash: ₹79,982.24 | Margin: ₹20,475.00
+ OPEN [NATGASMINI] LONG x1 | Entry ₹327.70 -> Live ₹334.80 | P&L: +₹1,775.00
```

## Active Open Positions (1)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **NATGASMINI** (`NATURALGAS`) | LONG (x1) | ₹20,475.00 | ₹327.70 | **₹334.80** | ₹333.08 | ₹333.55 / ₹338.62 | 🟢 **+₹1,775.00** |

## Recent Closed Trades (5)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,638.00 | EOD_2340_SQUARE_OFF | ₹90.00 | 🟢 **+₹1,030.00** | 2026-12-07 23:40 IST |
| **GOLDPETAL** | LONG x5 | ₹12,983.00 → ₹12,934.00 | EOD_2340_SQUARE_OFF | ₹125.00 | 🔴 **-₹375.00** | 2026-12-07 23:40 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,649.73 | T1_PARTIAL_1.5R | ₹90.00 | 🟢 **+₹912.70** | 2026-12-07 22:07 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹123.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹986.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-08 15:38 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 50.2).
- **[2026-12-08 15:38 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.5, 15m RSI 61.1).
- **[2026-12-08 15:35 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 49.6).
- **[2026-12-08 15:35 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.8, 15m RSI 61.7).
- **[2026-12-08 15:32 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.6, 15m RSI 52.9).
- **[2026-12-08 15:32 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 44.9, 15m RSI 56.9).
- **[2026-12-08 15:29 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 50.3).
- **[2026-12-08 15:29 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.5, 15m RSI 59.1).
- **[2026-12-08 15:26 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 50.3).
- **[2026-12-08 15:26 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.5, 15m RSI 59.1).
- **[2026-12-08 15:23 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 49.9).
- **[2026-12-08 15:23 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.5, 15m RSI 60.7).
- **[2026-12-08 15:20 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 48.4).
- **[2026-12-08 15:20 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.5, 15m RSI 59.9).
- **[2026-12-08 15:17 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 52.0).
- **[2026-12-08 15:17 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.5, 15m RSI 56.3).
- **[2026-12-08 15:14 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 53.0).
- **[2026-12-08 15:14 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.5, 15m RSI 59.9).
- **[2026-12-08 15:11 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 53.0).
- **[2026-12-08 15:11 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.5, 15m RSI 59.9).
