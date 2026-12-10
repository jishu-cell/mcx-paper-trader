# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-10 11:31 IST` | **Macro Regime:** `NORMAL | VIX -5.04% | DXY +0.02% | USDINR ₹92.62`
- **Portfolio Value:** `₹1,00,000.00` → **`₹100,136.24`** (🟢 **Net P&L:** `+₹136.24` / `+0.14%` | **Fees Paid:** `₹2,185.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹100,136.24 | Net P&L: +₹136.24 (+0.14%) | Cash: ₹78,798.74 | Margin: ₹21,362.50
- OPEN [NATGASMINI] LONG x1 | Entry ₹341.90 -> Live ₹341.80 | P&L: -₹25.00
```

## Active Open Positions (1)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **NATGASMINI** (`NATURALGAS`) | LONG (x1) | ₹21,362.50 | ₹341.90 | **₹341.80** | ₹337.67 | ₹348.25 / ₹353.74 | 🔴 **-₹25.00** |

## Recent Closed Trades (15)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **NATGASMINI** | LONG x1 | ₹335.60 → ₹341.70 | EOD_2340_SQUARE_OFF | ₹80.00 | 🟢 **+₹1,445.00** | 2026-12-09 23:40 IST |
| **GOLDPETAL** | LONG x19 | ₹13,003.00 → ₹12,987.00 | EOD_2340_SQUARE_OFF | ₹475.00 | 🔴 **-₹779.00** | 2026-12-09 23:40 IST |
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
- **[2026-12-10 11:31 IST]** OPENED [NATGASMINI] LONG x1 @ ₹341.80 | Margin ₹21,362 | SL ₹337.67 | T1 ₹348.25 | T2 ₹353.74
- **[2026-12-10 11:31 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.4, 15m RSI 41.9).
- **[2026-12-10 11:31 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 48.9, 15m RSI 50.4).
- **[2026-12-10 11:28 IST]** CAPITAL PROTECTED (₹100,161.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-10 10:29 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 57.6, 15m RSI 51.5).
- **[2026-12-10 10:29 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 47.1, 15m RSI 49.9).
- **[2026-12-10 10:29 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.9, 15m RSI 55.1).
- **[2026-12-10 10:26 IST]** CAPITAL PROTECTED (₹100,161.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-10 10:26 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 57.6, 15m RSI 51.5).
- **[2026-12-10 10:26 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 47.1, 15m RSI 49.9).
- **[2026-12-10 10:26 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.9, 15m RSI 55.1).
- **[2026-12-10 10:23 IST]** CAPITAL PROTECTED (₹100,161.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-10 10:23 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 57.6, 15m RSI 51.5).
- **[2026-12-10 10:23 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 47.1, 15m RSI 49.9).
- **[2026-12-10 10:23 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.9, 15m RSI 55.1).
- **[2026-12-10 10:20 IST]** CAPITAL PROTECTED (₹100,161.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-10 10:20 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 57.6, 15m RSI 50.2).
- **[2026-12-10 10:20 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 47.1, 15m RSI 49.8).
- **[2026-12-10 10:20 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.9, 15m RSI 54.2).
- **[2026-12-10 10:17 IST]** CAPITAL PROTECTED (₹100,161.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
