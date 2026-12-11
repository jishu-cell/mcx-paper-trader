# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-11 21:08 IST` | **Macro Regime:** `NORMAL | VIX -4.50% | DXY -0.25% | USDINR ₹92.32`
- **Portfolio Value:** `₹1,00,000.00` → **`₹97,546.24`** (🔴 **Net P&L:** `-₹2,453.76` / `-2.45%` | **Fees Paid:** `₹2,445.00`)

## Live Green/Red P&L Ticker
```diff
- EQUITY  | ₹97,546.24 | Net P&L: -₹2,453.76 (-2.45%) | Cash: ₹97,546.24 | Margin: ₹0.00
```

## Active Open Positions (0)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| *None* | - | - | - | - | - | - | Capital protected in cash |

## Recent Closed Trades (17)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **CRUDEOILM** | SHORT x2 | ₹7,600.00 → ₹7,664.00 | STOP_LOSS | ₹180.00 | 🔴 **-₹1,460.00** | 2026-12-10 15:31 IST |
| **NATGASMINI** | LONG x1 | ₹341.90 → ₹337.60 | STOP_LOSS | ₹80.00 | 🔴 **-₹1,155.00** | 2026-12-10 12:23 IST |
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
- **[2026-12-11 21:08 IST]** CAPITAL PROTECTED (₹97,546.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-11 21:08 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 56.7, 15m RSI 47.2).
- **[2026-12-11 21:08 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.0, 15m RSI 40.8).
- **[2026-12-11 21:08 IST]** SKIPPED [CRUDEOILM]: Oversold (1H RSI 17.0, 15m RSI 30.4) — avoiding short-into-bounce trap.
- **[2026-12-11 21:05 IST]** CAPITAL PROTECTED (₹97,546.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-11 21:05 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 56.7, 15m RSI 48.0).
- **[2026-12-11 21:05 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.0, 15m RSI 38.5).
- **[2026-12-11 21:05 IST]** SKIPPED [CRUDEOILM]: Oversold (1H RSI 17.0, 15m RSI 29.7) — avoiding short-into-bounce trap.
- **[2026-12-11 21:02 IST]** CAPITAL PROTECTED (₹97,546.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-11 21:02 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 56.7, 15m RSI 46.6).
- **[2026-12-11 21:02 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.0, 15m RSI 39.9).
- **[2026-12-11 21:02 IST]** SKIPPED [CRUDEOILM]: Oversold (1H RSI 17.0, 15m RSI 31.4) — avoiding short-into-bounce trap.
- **[2026-12-11 20:58 IST]** CAPITAL PROTECTED (₹97,546.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-11 20:58 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 56.7, 15m RSI 49.7).
- **[2026-12-11 20:58 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.0, 15m RSI 37.6).
- **[2026-12-11 20:58 IST]** SKIPPED [CRUDEOILM]: Oversold (1H RSI 17.0, 15m RSI 27.3) — avoiding short-into-bounce trap.
- **[2026-12-11 20:55 IST]** CAPITAL PROTECTED (₹97,546.24 100% Cash): Evaluated 2 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-11 20:55 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.0, 15m RSI 37.6).
- **[2026-12-11 20:55 IST]** SKIPPED [CRUDEOILM]: Oversold (1H RSI 17.0, 15m RSI 27.3) — avoiding short-into-bounce trap.
- **[2026-12-11 20:52 IST]** CAPITAL PROTECTED (₹97,546.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
