# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-08 10:11 IST` | **Macro Regime:** `SHOCK_VOLATILITY | VIX +7.34% | DXY +0.08% | USDINR ₹92.53`
- **Portfolio Value:** `₹1,00,000.00` → **`₹100,509.24`** (🟢 **Net P&L:** `+₹509.24` / `+0.51%` | **Fees Paid:** `₹660.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹100,509.24 | Net P&L: +₹509.24 (+0.51%) | Cash: ₹100,509.24 | Margin: ₹0.00
```

## Active Open Positions (0)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| *None* | - | - | - | - | - | - | Capital protected in cash |

## Recent Closed Trades (5)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,638.00 | EOD_2340_SQUARE_OFF | ₹90.00 | 🟢 **+₹1,040.00** | 2026-12-07 23:40 IST |
| **GOLDPETAL** | LONG x5 | ₹12,983.00 → ₹12,934.00 | EOD_2340_SQUARE_OFF | ₹125.00 | 🔴 **-₹370.00** | 2026-12-07 23:40 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,649.73 | T1_PARTIAL_1.5R | ₹90.00 | 🟢 **+₹922.70** | 2026-12-07 22:07 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹103.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹979.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-08 10:10 IST]** CAPITAL PROTECTED (₹100,509.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-08 10:10 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.1, 15m RSI 50.5).
- **[2026-12-08 10:10 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.4, 15m RSI 46.6).
- **[2026-12-08 10:10 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 29.2, 15m RSI 43.6).
- **[2026-12-08 10:07 IST]** CAPITAL PROTECTED (₹100,509.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-08 10:07 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.1, 15m RSI 50.5).
- **[2026-12-08 10:07 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.8, 15m RSI 45.3).
- **[2026-12-08 10:07 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 29.1, 15m RSI 41.4).
- **[2026-12-08 10:04 IST]** CAPITAL PROTECTED (₹100,509.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-08 10:04 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.1, 15m RSI 50.5).
- **[2026-12-08 10:04 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.6, 15m RSI 47.0).
- **[2026-12-08 10:04 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 29.2, 15m RSI 41.9).
- **[2026-12-08 10:01 IST]** CAPITAL PROTECTED (₹100,509.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-08 10:01 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.1, 15m RSI 48.0).
- **[2026-12-08 10:01 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.6, 15m RSI 49.1).
- **[2026-12-08 10:01 IST]** SKIPPED [CRUDEOILM]: Oversold (1H RSI 28.9, 15m RSI 40.5) — avoiding short-into-bounce trap.
- **[2026-12-08 09:58 IST]** CAPITAL PROTECTED (₹100,509.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-08 09:58 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 47.9, 15m RSI 55.2).
- **[2026-12-08 09:58 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.2, 15m RSI 48.3).
- **[2026-12-08 09:58 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 29.5, 15m RSI 43.1).
