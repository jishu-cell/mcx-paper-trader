# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-09 10:17 IST` | **Macro Regime:** `NORMAL | VIX -6.15% | DXY +0.00% | USDINR ₹92.51`
- **Portfolio Value:** `₹1,00,000.00` → **`₹102,742.24`** (🟢 **Net P&L:** `+₹2,742.24` / `+2.74%` | **Fees Paid:** `₹900.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹102,742.24 | Net P&L: +₹2,742.24 (+2.74%) | Cash: ₹102,742.24 | Margin: ₹0.00
```

## Active Open Positions (0)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| *None* | - | - | - | - | - | - | Capital protected in cash |

## Recent Closed Trades (8)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **NATGASMINI** | LONG x1 | ₹333.60 → ₹336.00 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🟢 **+₹520.00** | 2026-12-08 23:34 IST |
| **NATGASMINI** | LONG x1 | ₹332.00 → ₹331.90 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🔴 **-₹105.00** | 2026-12-08 18:52 IST |
| **NATGASMINI** | LONG x1 | ₹327.70 → ₹335.50 | BREAKEVEN_TRAIL_STOP | ₹80.00 | 🟢 **+₹1,870.00** | 2026-12-08 17:00 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,638.00 | EOD_2340_SQUARE_OFF | ₹90.00 | 🟢 **+₹1,030.00** | 2026-12-07 23:40 IST |
| **GOLDPETAL** | LONG x5 | ₹12,983.00 → ₹12,934.00 | EOD_2340_SQUARE_OFF | ₹125.00 | 🔴 **-₹375.00** | 2026-12-07 23:40 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,649.73 | T1_PARTIAL_1.5R | ₹90.00 | 🟢 **+₹912.70** | 2026-12-07 22:07 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹123.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹986.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-09 10:16 IST]** CAPITAL PROTECTED (₹102,742.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 10:16 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.7, 15m RSI 50.5).
- **[2026-12-09 10:16 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.6, 15m RSI 63.2).
- **[2026-12-09 10:16 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.5, 15m RSI 59.3).
- **[2026-12-09 10:13 IST]** CAPITAL PROTECTED (₹102,742.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 10:13 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.7, 15m RSI 49.1).
- **[2026-12-09 10:13 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.6, 15m RSI 62.6).
- **[2026-12-09 10:13 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.5, 15m RSI 57.8).
- **[2026-12-09 10:10 IST]** CAPITAL PROTECTED (₹102,742.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 10:10 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.7, 15m RSI 49.1).
- **[2026-12-09 10:10 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.6, 15m RSI 62.6).
- **[2026-12-09 10:10 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.5, 15m RSI 57.8).
- **[2026-12-09 10:07 IST]** CAPITAL PROTECTED (₹102,742.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 10:07 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.7, 15m RSI 53.4).
- **[2026-12-09 10:07 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.6, 15m RSI 61.6).
- **[2026-12-09 10:07 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.5, 15m RSI 56.7).
- **[2026-12-09 10:04 IST]** CAPITAL PROTECTED (₹102,742.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 10:04 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.7, 15m RSI 51.1).
- **[2026-12-09 10:04 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.6, 15m RSI 63.2).
- **[2026-12-09 10:04 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 54.5, 15m RSI 56.3).
