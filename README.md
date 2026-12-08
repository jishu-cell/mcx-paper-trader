# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-08 17:34 IST` | **Macro Regime:** `NORMAL | VIX -4.56% | DXY +0.27% | USDINR ₹92.53`
- **Portfolio Value:** `₹1,00,000.00` → **`₹102,402.24`** (🟢 **Net P&L:** `+₹2,402.24` / `+2.40%` | **Fees Paid:** `₹740.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹102,402.24 | Net P&L: +₹2,402.24 (+2.40%) | Cash: ₹81,583.49 | Margin: ₹20,743.75
+ OPEN [NATGASMINI] LONG x1 | Entry ₹332.00 -> Live ₹332.30 | P&L: +₹75.00
```

## Active Open Positions (1)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **NATGASMINI** (`NATURALGAS`) | LONG (x1) | ₹20,743.75 | ₹332.00 | **₹332.30** | ₹328.22 | ₹337.67 / ₹342.58 | 🟢 **+₹75.00** |

## Recent Closed Trades (6)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **NATGASMINI** | LONG x1 | ₹327.70 → ₹335.50 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🟢 **+₹1,870.00** | 2026-12-08 17:00 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,638.00 | EOD_2340_SQUARE_OFF | ₹90.00 | 🟢 **+₹1,030.00** | 2026-12-07 23:40 IST |
| **GOLDPETAL** | LONG x5 | ₹12,983.00 → ₹12,934.00 | EOD_2340_SQUARE_OFF | ₹125.00 | 🔴 **-₹375.00** | 2026-12-07 23:40 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,649.73 | T1_PARTIAL_1.5R | ₹90.00 | 🟢 **+₹912.70** | 2026-12-07 22:07 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹123.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹986.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-08 17:32 IST]** OPENED [NATGASMINI] LONG x1 @ ₹331.90 | Margin ₹20,744 | SL ₹328.22 | T1 ₹337.67 | T2 ₹342.58
- **[2026-12-08 17:32 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 55.2, 15m RSI 53.7).
- **[2026-12-08 17:32 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.7, 15m RSI 68.7).
- **[2026-12-08 17:29 IST]** CAPITAL PROTECTED (₹102,327.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-08 17:29 IST]** SKIPPED [NATGASMINI]: Overbought (1H RSI 76.2, 15m RSI 55.6) — skipping chase.
- **[2026-12-08 17:29 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.2, 15m RSI 51.9).
- **[2026-12-08 17:29 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 70.1).
- **[2026-12-08 17:26 IST]** CAPITAL PROTECTED (₹102,327.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-08 17:26 IST]** SKIPPED [NATGASMINI]: Overbought (1H RSI 76.2, 15m RSI 55.6) — skipping chase.
- **[2026-12-08 17:26 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.2, 15m RSI 51.9).
- **[2026-12-08 17:26 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 70.1).
- **[2026-12-08 17:23 IST]** CAPITAL PROTECTED (₹102,327.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-08 17:23 IST]** SKIPPED [NATGASMINI]: Overbought (1H RSI 76.2, 15m RSI 55.6) — skipping chase.
- **[2026-12-08 17:23 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.2, 15m RSI 51.7).
- **[2026-12-08 17:23 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 70.7).
- **[2026-12-08 17:20 IST]** CAPITAL PROTECTED (₹102,327.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-08 17:20 IST]** SKIPPED [NATGASMINI]: Overbought (1H RSI 76.2, 15m RSI 58.4) — skipping chase.
- **[2026-12-08 17:20 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.2, 15m RSI 49.2).
- **[2026-12-08 17:20 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 68.8).
- **[2026-12-08 17:17 IST]** CAPITAL PROTECTED (₹102,327.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
