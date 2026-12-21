# MCX Commodity Real-Time Paper Portfolio (₹1,00,000)

[![Local Live 2s App](https://img.shields.io/badge/⚡_Local_Live_2s_App-22c55e?style=for-the-badge)](http://127.0.0.1:8766) [![Auto Square-Off](https://img.shields.io/badge/⏰_Market_Close_23:55_IST-0ea5e9?style=for-the-badge)](#)

![Live Portfolio Summary](./reports/portfolio_banner.svg)

![Active Open Positions](./reports/positions_board.svg)

![Portfolio Equity Curve](./reports/equity_chart.svg)

- **Updated:** `2026-12-21 18:45 IST` | **Macro Regime:** `NORMAL | VIX -0.17% | DXY -0.14% | USDINR ₹92.36`
- **Portfolio Value:** `₹1,00,000.00` → **`₹96,413.29`** (🔴 **Net P&L:** `-₹3,586.71` / `-3.59%` | **Fees Paid:** `₹3,070.00`)

## Live Green/Red P&L Ticker
```diff
- EQUITY  | ₹96,413.29 | Net P&L: -₹3,586.71 (-3.59%) | Cash: ₹36,289.44 | Margin: ₹60,158.85
- OPEN [CRUDEOILM] SHORT x1 | Entry ₹7,510.00 -> Live ₹7,539.00 | P&L: -₹290.00
+ OPEN [GOLDPETAL] SHORT x10 | Entry ₹12,558.00 -> Live ₹12,545.00 | P&L: +₹130.00
+ OPEN [NATGASMINI] SHORT x1 | Entry ₹324.90 -> Live ₹324.40 | P&L: +₹125.00
```

## Active Open Positions (3)
| Contract | Side | Margin | Entry | Live Price | Stop-Loss | T1 / T2 | Unrealized P&L |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **CRUDEOILM** (`CRUDEOIL`) | SHORT (x1) | ₹24,783.00 | ₹7,510.00 | **₹7,539.00** | ₹7,579.65 | ₹7,405.52 / ₹7,314.98 | 🔴 **-₹290.00** |
| **GOLDPETAL** (`GOLD`) | SHORT (x10) | ₹15,069.60 | ₹12,558.00 | **₹12,545.00** | ₹12,558.00 | ₹12,434.28 / ₹12,327.06 | 🟢 **+₹130.00** |
| **NATGASMINI** (`NATURALGAS`) | SHORT (x1) | ₹20,306.25 | ₹324.90 | **₹324.40** | ₹324.90 | ₹318.81 / ₹313.53 | 🟢 **+₹125.00** |

## Recent Closed Trades (22)
| Contract | Side | Entry → Exit | Exit Reason | Fees | Net P&L | Closed At |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| **NATGASMINI** | SHORT x1 | ₹332.20 → ₹330.70 | EOD_2340_SQUARE_OFF | ₹80.00 | 🟢 **+₹295.00** | 2026-12-18 23:40 IST |
| **GOLDPETAL** | SHORT x6 | ₹12,661.00 → ₹12,587.00 | EOD_2340_SQUARE_OFF | ₹150.00 | 🟢 **+₹294.00** | 2026-12-18 23:40 IST |
| **CRUDEOILM** | SHORT x1 | ₹7,450.00 → ₹7,509.60 | STOP_LOSS | ₹90.00 | 🔴 **-₹686.00** | 2026-12-18 21:03 IST |
| **GOLDPETAL** | SHORT x5 | ₹12,661.00 → ₹12,542.91 | T1_PARTIAL_1.5R | ₹125.00 | 🟢 **+₹465.45** | 2026-12-18 15:47 IST |
| **CRUDEOILM** | SHORT x2 | ₹7,014.00 → ₹7,078.32 | STOP_LOSS | ₹180.00 | 🔴 **-₹1,466.40** | 2026-12-18 08:12 IST |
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

## Risk Manager & Decision Log
- **[2026-12-21 18:45 IST]** WAIT (EVENT BLACKOUT): High-impact US macro / NFP window (18:45-19:15 IST) — waiting for spike to settle.
- **[2026-12-21 18:35 IST]** PRE-EVENT SHIELD [NATGASMINI] profit >= +0.20R ahead of US macro spike -> SL locked at Breakeven ₹324.90
- **[2026-12-21 18:35 IST]** PRE-EVENT SHIELD [GOLDPETAL] profit >= +0.20R ahead of US macro spike -> SL locked at Breakeven ₹12,558.00
- **[2026-12-21 14:24 IST]** OPENED [NATGASMINI] SHORT x1 @ ₹324.90 | Margin ₹20,306 | SL ₹328.96 | T1 ₹318.81 | T2 ₹313.53
- **[2026-12-21 14:21 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 41.1, 15m RSI 53.0).
- **[2026-12-21 14:18 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 42.1, 15m RSI 55.2).
- **[2026-12-21 14:15 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 43.4, 15m RSI 57.3).
- **[2026-12-21 14:11 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 42.1, 15m RSI 55.2).
- **[2026-12-21 14:08 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 41.3, 15m RSI 53.8).
- **[2026-12-21 14:05 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 41.6, 15m RSI 54.0).
- **[2026-12-21 14:02 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 41.9, 15m RSI 54.9).
- **[2026-12-21 13:56 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 41.5, 15m RSI 54.2).
- **[2026-12-21 13:53 IST]** SKIPPED [NATGASMINI] SHORT: 1-lot risk ₹1,268 (cap ₹1,115) or margin ₹20,319 exceeds safe budget.
- **[2026-12-21 13:50 IST]** SKIPPED [NATGASMINI]: No clean ORB + 1H/1D EMA20 alignment (1H RSI 39.9, 15m RSI 51.5).
- **[2026-12-21 13:47 IST]** SKIPPED [NATGASMINI] SHORT: 1-lot risk ₹1,268 (cap ₹1,115) or margin ₹20,338 exceeds safe budget.
- **[2026-12-21 13:44 IST]** SKIPPED [NATGASMINI] SHORT: 1-lot risk ₹1,222 (cap ₹1,115) or margin ₹20,275 exceeds safe budget.
- **[2026-12-21 13:41 IST]** SKIPPED [NATGASMINI] SHORT: 1-lot risk ₹1,225 (cap ₹1,115) or margin ₹20,281 exceeds safe budget.
- **[2026-12-21 13:38 IST]** SKIPPED [NATGASMINI] SHORT: 1-lot risk ₹1,308 (cap ₹1,115) or margin ₹20,275 exceeds safe budget.
- **[2026-12-21 13:35 IST]** SKIPPED [NATGASMINI] SHORT: 1-lot risk ₹1,305 (cap ₹1,115) or margin ₹20,256 exceeds safe budget.
- **[2026-12-21 13:32 IST]** SKIPPED [NATGASMINI] SHORT: 1-lot risk ₹1,300 (cap ₹1,114) or margin ₹20,206 exceeds safe budget.
