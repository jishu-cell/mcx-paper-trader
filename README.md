# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-09 13:42 IST` | **Macro Regime:** `NORMAL | VIX -6.15% | DXY +0.04% | USDINR ₹92.49`
- **Portfolio Value:** `₹1,00,000.00` → **`₹101,342.24`** (🟢 **Net P&L:** `+₹1,342.24` / `+1.34%` | **Fees Paid:** `₹1,080.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹101,342.24 | Net P&L: +₹1,342.24 (+1.34%) | Cash: ₹101,342.24 | Margin: ₹0.00
```

## Active Open Positions (0)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| *None* | - | - | - | - | - | - | Capital protected in cash |

## Recent Closed Trades (9)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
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
- **[2026-12-09 13:42 IST]** CAPITAL PROTECTED (₹101,342.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 13:42 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.4, 15m RSI 47.9).
- **[2026-12-09 13:42 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.4, 15m RSI 55.6).
- **[2026-12-09 13:42 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 57.7, 15m RSI 62.6).
- **[2026-12-09 13:38 IST]** CAPITAL PROTECTED (₹101,342.24 100% Cash): Evaluated 2 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 13:38 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.4, 15m RSI 47.9).
- **[2026-12-09 13:38 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.5, 15m RSI 55.8).
- **[2026-12-09 13:35 IST]** CAPITAL PROTECTED (₹101,342.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 13:35 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 49.9, 15m RSI 46.7).
- **[2026-12-09 13:35 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 52.0, 15m RSI 56.7).
- **[2026-12-09 13:35 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 57.1, 15m RSI 60.8).
- **[2026-12-09 13:32 IST]** CAPITAL PROTECTED (₹101,342.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 13:32 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 48.6, 15m RSI 43.6).
- **[2026-12-09 13:32 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.9, 15m RSI 56.5).
- **[2026-12-09 13:32 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 56.1, 15m RSI 58.0).
- **[2026-12-09 13:29 IST]** CAPITAL PROTECTED (₹101,342.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 13:29 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 53.9, 15m RSI 40.2).
- **[2026-12-09 13:29 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 44.8, 15m RSI 53.1).
- **[2026-12-09 13:29 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 47.0, 15m RSI 65.9).
- **[2026-12-09 13:26 IST]** CAPITAL PROTECTED (₹101,342.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
