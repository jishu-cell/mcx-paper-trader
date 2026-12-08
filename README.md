# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-08 16:16 IST` | **Macro Regime:** `NORMAL | VIX -3.83% | DXY +0.13% | USDINR ₹92.53`
- **Portfolio Value:** `₹1,00,000.00` → **`₹102,932.24`** (🟢 **Net P&L:** `+₹2,932.24` / `+2.93%` | **Fees Paid:** `₹660.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹102,932.24 | Net P&L: +₹2,932.24 (+2.93%) | Cash: ₹79,982.24 | Margin: ₹20,475.00
+ OPEN [NATGASMINI] LONG x1 | Entry ₹327.70 -> Live ₹337.60 | P&L: +₹2,475.00
```

## Active Open Positions (1)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **NATGASMINI** (`NATURALGAS`) | LONG (x1) | ₹20,475.00 | ₹327.70 | **₹337.60** | ₹335.38 | ₹333.55 / ₹338.62 | 🟢 **+₹2,475.00** |

## Recent Closed Trades (5)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,638.00 | EOD_2340_SQUARE_OFF | ₹90.00 | 🟢 **+₹1,030.00** | 2026-12-07 23:40 IST |
| **GOLDPETAL** | LONG x5 | ₹12,983.00 → ₹12,934.00 | EOD_2340_SQUARE_OFF | ₹125.00 | 🔴 **-₹375.00** | 2026-12-07 23:40 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,649.73 | T1_PARTIAL_1.5R | ₹90.00 | 🟢 **+₹912.70** | 2026-12-07 22:07 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹123.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹986.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-08 16:15 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 53.6).
- **[2026-12-08 16:15 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.7, 15m RSI 62.3).
- **[2026-12-08 16:12 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 54.5).
- **[2026-12-08 16:12 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.7, 15m RSI 57.8).
- **[2026-12-08 16:09 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 54.5).
- **[2026-12-08 16:09 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.7, 15m RSI 57.8).
- **[2026-12-08 16:06 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 52.5).
- **[2026-12-08 16:06 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.7, 15m RSI 56.7).
- **[2026-12-08 16:03 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 54.4).
- **[2026-12-08 16:03 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.7, 15m RSI 57.0).
- **[2026-12-08 16:00 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 51.5).
- **[2026-12-08 16:00 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.7, 15m RSI 58.1).
- **[2026-12-08 15:57 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 51.9).
- **[2026-12-08 15:57 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.7, 15m RSI 53.6).
- **[2026-12-08 15:54 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 51.9).
- **[2026-12-08 15:54 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.7, 15m RSI 53.6).
- **[2026-12-08 15:51 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 52.2).
- **[2026-12-08 15:51 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.7, 15m RSI 53.6).
- **[2026-12-08 15:48 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.4, 15m RSI 52.8).
- **[2026-12-08 15:48 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.7, 15m RSI 58.3).
