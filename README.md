# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-09 11:48 IST` | **Macro Regime:** `NORMAL | VIX -6.15% | DXY +0.02% | USDINR ₹92.38`
- **Portfolio Value:** `₹1,00,000.00` → **`₹102,722.24`** (🟢 **Net P&L:** `+₹2,722.24` / `+2.72%` | **Fees Paid:** `₹900.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹102,722.24 | Net P&L: +₹2,722.24 (+2.72%) | Cash: ₹52,549.24 | Margin: ₹50,193.00
- OPEN [CRUDEOILM] SHORT x2 | Entry ₹7,604.00 -> Live ₹7,605.00 | P&L: -₹20.00
```

## Active Open Positions (1)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **CRUDEOILM** (`CRUDEOIL`) | SHORT (x2) | ₹50,193.00 | ₹7,604.00 | **₹7,605.00** | ₹7,663.92 | ₹7,514.12 / ₹7,436.22 | 🔴 **-₹20.00** |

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
- **[2026-12-09 11:48 IST]** SKIPPED [NATGASMINI] LONG: 1-lot risk ₹898 (cap ₹1,182) or margin ₹20,888 exceeds safe budget.
- **[2026-12-09 11:48 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.9, 15m RSI 43.7).
- **[2026-12-09 11:48 IST]** OPENED [CRUDEOILM] SHORT x2 @ ₹7,605.00 | Margin ₹50,193 | SL ₹7,663.92 | T1 ₹7,514.12 | T2 ₹7,436.22
- **[2026-12-09 11:45 IST]** CAPITAL PROTECTED (₹102,742.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 11:45 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.8, 15m RSI 56.6).
- **[2026-12-09 11:45 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.9, 15m RSI 43.6).
- **[2026-12-09 11:45 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.3, 15m RSI 45.8).
- **[2026-12-09 11:42 IST]** CAPITAL PROTECTED (₹102,742.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 11:42 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.8, 15m RSI 47.5).
- **[2026-12-09 11:42 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.9, 15m RSI 43.7).
- **[2026-12-09 11:42 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.3, 15m RSI 45.8).
- **[2026-12-09 11:39 IST]** CAPITAL PROTECTED (₹102,742.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 11:39 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.8, 15m RSI 47.5).
- **[2026-12-09 11:39 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.9, 15m RSI 43.7).
- **[2026-12-09 11:39 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 50.3, 15m RSI 45.8).
- **[2026-12-09 11:36 IST]** CAPITAL PROTECTED (₹102,742.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
- **[2026-12-09 11:36 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.3, 15m RSI 49.2).
- **[2026-12-09 11:36 IST]** SKIPPED [GOLDPETAL]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.6, 15m RSI 43.4).
- **[2026-12-09 11:36 IST]** SKIPPED [CRUDEOILM]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 51.4, 15m RSI 48.4).
- **[2026-12-09 11:33 IST]** CAPITAL PROTECTED (₹102,742.24 100% Cash): Evaluated 3 contracts — none passed strict Anti-Chase & Risk filters right now.
