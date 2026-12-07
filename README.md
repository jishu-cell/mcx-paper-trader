# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-07 21:41 IST` | **Macro Regime:** `SHOCK_VOLATILITY | VIX +7.34% | DXY -0.20% | USDINR ₹92.72`
- **Portfolio Value:** `₹1,00,000.00` → **`₹99,826.54`** (🔴 **Net P&L:** `-₹173.46` / `-0.17%` | **Fees Paid:** `₹355.00`)

## Live Green/Red P&L Ticker
```diff
- EQUITY  | ₹99,826.54 | Net P&L: -₹173.46 (-0.17%) | Cash: ₹39,970.14 | Margin: ₹58,946.40
- OPEN [GOLDPETAL] LONG x5 | Entry ₹12,983.00 -> Live ₹12,961.00 | P&L: -₹110.00
+ OPEN [CRUDEOILM] SHORT x2 | Entry ₹7,751.00 -> Live ₹7,700.00 | P&L: +₹1,020.00
```

## Active Open Positions (2)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **GOLDPETAL** (`GOLD`) | LONG (x5) | ₹7,789.80 | ₹12,983.00 | **₹12,961.00** | ₹12,833.69 | ₹13,206.97 / ₹13,401.07 | 🔴 **-₹110.00** |
| **CRUDEOILM** (`CRUDEOIL`) | SHORT (x2) | ₹51,156.60 | ₹7,751.00 | **₹7,700.00** | ₹7,818.51 | ₹7,649.73 / ₹7,561.97 | 🟢 **+₹1,020.00** |

## Recent Closed Trades (2)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹103.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹979.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-07 21:38 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.7, 15m RSI 51.0).
- **[2026-12-07 21:35 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.4, 15m RSI 50.6).
- **[2026-12-07 21:32 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 42.2, 15m RSI 53.8).
- **[2026-12-07 21:28 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 44.2, 15m RSI 56.8).
- **[2026-12-07 21:25 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.0, 15m RSI 55.4).
- **[2026-12-07 21:22 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.4, 15m RSI 55.8).
- **[2026-12-07 21:19 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.3, 15m RSI 55.8).
- **[2026-12-07 21:16 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.2, 15m RSI 58.1).
- **[2026-12-07 21:13 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.3, 15m RSI 58.5).
- **[2026-12-07 21:09 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.3, 15m RSI 60.7).
- **[2026-12-07 21:06 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 46.6, 15m RSI 60.6).
- **[2026-12-07 21:03 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 45.4, 15m RSI 59.8).
- **[2026-12-07 21:00 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 44.6, 15m RSI 58.4).
- **[2026-12-07 20:57 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 44.6, 15m RSI 58.8).
- **[2026-12-07 20:54 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 42.1, 15m RSI 54.8).
- **[2026-12-07 20:50 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.4, 15m RSI 52.6).
- **[2026-12-07 20:47 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 36.1, 15m RSI 48.3).
- **[2026-12-07 20:44 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 35.9, 15m RSI 47.8).
- **[2026-12-07 20:41 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 37.4, 15m RSI 49.9).
- **[2026-12-07 20:38 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 36.2, 15m RSI 48.3).
