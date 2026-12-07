# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-07 22:40 IST` | **Macro Regime:** `SHOCK_VOLATILITY | VIX +8.44% | DXY -0.21% | USDINR ₹92.72`
- **Portfolio Value:** `₹1,00,000.00` → **`₹101,014.24`** (🟢 **Net P&L:** `+₹1,014.24` / `+1.01%` | **Fees Paid:** `₹445.00`)

## Live Green/Red P&L Ticker
```diff
+ EQUITY  | ₹101,014.24 | Net P&L: +₹1,014.24 (+1.01%) | Cash: ₹66,471.14 | Margin: ₹33,368.10
- OPEN [GOLDPETAL] LONG x5 | Entry ₹12,983.00 -> Live ₹12,970.00 | P&L: -₹65.00
+ OPEN [CRUDEOILM] SHORT x1 | Entry ₹7,751.00 -> Live ₹7,627.00 | P&L: +₹1,240.00
```

## Active Open Positions (2)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **GOLDPETAL** (`GOLD`) | LONG (x5) | ₹7,789.80 | ₹12,983.00 | **₹12,970.00** | ₹12,833.69 | ₹13,206.97 / ₹13,401.07 | 🔴 **-₹65.00** |
| **CRUDEOILM** (`CRUDEOIL`) | SHORT (x1) | ₹25,578.30 | ₹7,751.00 | **₹7,627.00** | ₹7,689.69 | ₹7,649.73 / ₹7,561.97 | 🟢 **+₹1,240.00** |

## Recent Closed Trades (3)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **CRUDEOILM** | SHORT x1 | ₹7,751.00 → ₹7,649.73 | T1_PARTIAL_1.5R | ₹90.00 | 🟢 **+₹922.70** | 2026-12-07 22:07 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,772.00 → ₹7,768.18 | BREAKEVEN_TRAIL_STOP | ₹180.00 | 🔴 **-₹103.60** | 2026-12-07 19:02 IST |
| **GOLDPETAL** | SHORT x7 | ₹12,638.00 → ₹12,752.98 | STOP_LOSS | ₹175.00 | 🔴 **-₹979.86** | 2026-12-04 19:01 IST |

## Risk Manager & Decision Log
- **[2026-12-07 22:39 IST]** NO NEW ENTRY: Past 22:30 IST cutoff (avoiding late-session illiquidity before 23:40 square-off).
- **[2026-12-07 22:26 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.0, 15m RSI 53.7).
- **[2026-12-07 22:23 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 42.0, 15m RSI 52.7).
- **[2026-12-07 22:20 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 42.0, 15m RSI 52.8).
- **[2026-12-07 22:17 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 41.7, 15m RSI 52.3).
- **[2026-12-07 22:14 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 41.7, 15m RSI 52.5).
- **[2026-12-07 22:10 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 38.2, 15m RSI 48.5).
- **[2026-12-07 22:07 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 38.7, 15m RSI 49.5).
- **[2026-12-07 22:07 IST]** TRAIL ARMED [CRUDEOILM] reached T1 ₹7,649.73 -> SL moved to Breakeven ₹7,751.00
- **[2026-12-07 22:07 IST]** CLOSED [CRUDEOILM] SHORT x1 (T1_PARTIAL_1.5R) | Entry ₹7,751.00 -> Exit ₹7,649.73 | Net P&L: +₹922.70
- **[2026-12-07 22:04 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 40.5, 15m RSI 51.3).
- **[2026-12-07 21:57 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 42.0, 15m RSI 52.9).
- **[2026-12-07 21:54 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 44.0, 15m RSI 55.5).
- **[2026-12-07 21:52 IST]** RISK-FREE [CRUDEOILM] +0.85R reached -> SL shifted to Breakeven ₹7,751.00
- **[2026-12-07 21:51 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 44.3, 15m RSI 54.8).
- **[2026-12-07 21:48 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 42.7, 15m RSI 54.0).
- **[2026-12-07 21:45 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 38.5, 15m RSI 49.4).
- **[2026-12-07 21:41 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 38.2, 15m RSI 48.9).
- **[2026-12-07 21:38 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.7, 15m RSI 51.0).
- **[2026-12-07 21:35 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.4, 15m RSI 50.6).
