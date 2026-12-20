# Strategy Scan (MT5) — ***286 (Exness-MT5Real39)
Scan: 2026.12.20 18:50:10 UTC · history 2026.12.12 → 2026.12.20 · 67 trades · balance 168.96 USD

> Ye sab trade history se nikala andaaza hai (EA ka asli code nahi). "pakka" = data se saaf dikh raha, "kamzor" = kam data.

## EA magic 44455 — 19 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 7 / SELL 12 | pakka |
| Entry kab | M5 candle khulte hi (90.9% entries candle ke pehle 10 sec me) | pakka |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Lot | Shuru 0.01 (min 0.01, max 0.01) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $0.87 hote hi band (median $0.87) | kamzor (kam data) |
| SL | ≈ 20000.0 points (47.4% trades par SL) | achha andaaza |
| Trailing / BE | 50.0% SL-close profit me — trailing/breakeven lagta hai (median 3350.0 pts lock) | achha andaaza |
| Pending order | Market se ≈ 147877.0 points door; na lage to ~15.0 ghante me cancel/expire (fill 27.3%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-2.0 · closed DD $-2.22 | pakka |
| Result | Net $10.16 · jeet 78.9% · PF 2.63 · 2.6 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 44455
Timeframe = M5
EntryRule = M5: 20-candle high/low breakout → BUY, warna SELL
StartLot = 0.01
BasketTargetUSD = 0.87
SLPoints = 20000.0
PendingDistancePoints = 147877.0
PendingExpiryHours = 15.0
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (31 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (30 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (17 entries, trend)
- [M5] EMA20 > EMA50 → SELL, warna BUY — 60.7% (33 entries, ulta (reversal))
- [M5] Close > EMA50 → SELL, warna BUY — 60.7% (33 entries, ulta (reversal))
- [M15] Close > EMA20 → SELL, warna BUY — 60.7% (33 entries, ulta (reversal))
**RSI14 entry par:** M5 BUY med 50.0 (18.4–78.8), SELL med 52.9 (23.2–66.1); M15 BUY med 47.5 (23.0–75.3), SELL med 50.9 (19.9–68.0); H1 BUY med 48.6 (21.6–69.0), SELL med 46.6 (34.8–67.6)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=2, 4:00=1, 5:00=3, 7:00=2, 8:00=2, 10:00=3, 11:00=3, 12:00=1, 13:00=1, 14:00=2, 15:00=1, 16:00=2, 17:00=1, 18:00=1, 19:00=1, 20:00=4, 21:00=1, 23:00=1
**Din:** Som=4, Mangal=3, Budh=4, Guru=3, Shukra=5, Shani=9, Ravi=5

## EA magic 222244 — 18 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 5 / SELL 13 | pakka |
| Entry kab | M30 candle khulte hi (85.7% entries candle ke pehle 10 sec me) | pakka |
| Trading time (IST) | 18:00–15:59 (entry wale ghante: 0, 1, 3, 4, 5, 6, 7, 10, 11, 12, 14, 15, 18, 20, 21, 22, 23) | achha andaaza |
| Direction rule (andaaza) | Close > EMA100 → SELL, warna BUY [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | BUY entries me 'Close > EMA50' 11.8% (normal 49.5%) [M5] | achha andaaza |
| Filter (andaaza) | BUY entries me 'Close > EMA200' 11.8% (normal 49.4%) [M5] | achha andaaza |
| Lot | Auto: har $55.0 balance par 0.01 lot | achha andaaza |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $4.68 hote hi band (median $5.13) | kamzor (kam data) |
| TP | ≈ 1000000.0 points (22.2% trades par TP) | achha andaaza |
| SL | ≈ 50000.0 points (22.2% trades par SL) | achha andaaza |
| Pending order | Market se ≈ 85429.0 points door; na lage to ~5.2 ghante me cancel/expire (fill 14.3%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-3.0 · closed DD $-4.0 | pakka |
| Result | Net $28.44 · jeet 72.2% · PF 3.56 · 2.4 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 222244
Timeframe = M30
EntryRule = M5: Close > EMA100 → SELL, warna BUY
RiskBalancePer001 = 55.0
BasketTargetUSD = 4.68
TPPoints = 1000000.0
SLPoints = 50000.0
PendingDistancePoints = 85429.0
PendingExpiryHours = 5.2
```
**Direction rules (top match):**
- [M5] Close > EMA100 → SELL, warna BUY — 100.0% (28 entries, ulta (reversal))
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (22 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (16 entries, trend)
- [M15] RSI14 > 50 → SELL, warna BUY — 97.1% (28 entries, ulta (reversal))
- [M5] Close > EMA20 → SELL, warna BUY — 89.6% (28 entries, ulta (reversal))
- [M15] Close > EMA20 → SELL, warna BUY — 88.0% (28 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M5] BUY: Close > EMA50 — entries me 11.8%, normal 49.5%
- [M5] BUY: Close > EMA200 — entries me 11.8%, normal 49.4%
- [M15] BUY: Close > EMA50 — entries me 11.8%, normal 48.7%
- [M15] BUY: Pichhli candle green — entries me 11.8%, normal 47.8%
- [M15] SELL: Close > EMA50 — entries me 81.8%, normal 48.7%
- [M5] SELL: Close > EMA50 — entries me 81.8%, normal 49.5%
**RSI14 entry par:** M5 BUY med 40.0 (20.2–52.3), SELL med 61.1 (45.2–75.6); M15 BUY med 45.9 (30.0–51.6), SELL med 57.0 (50.2–76.2); H1 BUY med 43.3 (38.1–65.0), SELL med 48.6 (33.0–66.9)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=1, 3:00=2, 4:00=2, 5:00=1, 6:00=1, 7:00=1, 10:00=1, 11:00=1, 12:00=1, 14:00=4, 15:00=2, 18:00=2, 20:00=2, 21:00=3, 22:00=1, 23:00=2
**Din:** Som=4, Mangal=5, Budh=7, Guru=1, Shukra=1, Shani=2, Ravi=8

## EA magic 44447 — 17 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 5 / SELL 12 | pakka |
| Entry kab | M5 candle khulte hi (85.3% entries candle ke pehle 10 sec me) | pakka |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | SELL entries me 'Pichhli candle badi (avg se 1.5x)' 35.3% (normal 13.1%) [M15] | achha andaaza |
| Lot | Shuru 0.01 (min 0.01, max 0.02) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $0.57 hote hi band (median $0.57) | kamzor (kam data) |
| SL | ≈ 20000.0 points (47.1% trades par SL) | achha andaaza |
| Trailing / BE | 60.0% SL-close profit me — trailing/breakeven lagta hai (median 4500.0 pts lock) | achha andaaza |
| Pending order | Market se ≈ 154923.0 points door; na lage to ~15.0 ghante me cancel/expire (fill 23.5%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-2.0 · closed DD $-3.06 | pakka |
| Result | Net $10.92 · jeet 82.4% · PF 3.04 · 2.3 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 44447
Timeframe = M5
EntryRule = M5: 20-candle high/low breakout → BUY, warna SELL
StartLot = 0.01
BasketTargetUSD = 0.57
SLPoints = 20000.0
PendingDistancePoints = 154923.0
PendingExpiryHours = 15.0
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (32 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (32 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (19 entries, trend)
- [M5] EMA20 > EMA50 → SELL, warna BUY — 58.8% (34 entries, ulta (reversal))
- [M5] Pichhli 2 candle green → BUY, warna SELL — 58.8% (34 entries, trend)
- [M5] Pichhli candle green → BUY, warna SELL — 55.9% (34 entries, trend)
**Filters (entries vs normal market):**
- [M15] SELL: Pichhli candle badi (avg se 1.5x) — entries me 35.3%, normal 13.1%
**RSI14 entry par:** M5 BUY med 51.3 (18.4–78.8), SELL med 50.1 (23.2–67.3); M15 BUY med 47.5 (23.0–75.3), SELL med 50.2 (19.9–68.0); H1 BUY med 48.6 (21.6–69.0), SELL med 49.0 (34.8–69.0)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=2, 3:00=1, 4:00=1, 5:00=3, 7:00=2, 8:00=2, 10:00=2, 11:00=3, 12:00=1, 13:00=3, 14:00=1, 15:00=1, 16:00=2, 17:00=1, 18:00=1, 19:00=1, 20:00=4, 22:00=1, 23:00=1
**Din:** Som=4, Mangal=3, Budh=4, Guru=4, Shukra=5, Shani=9, Ravi=5

## EA magic 44454 — 3 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | kamzor (kam data) |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 1 / SELL 2 | pakka |
| Entry kab | M5 candle khulte hi (80.0% entries candle ke pehle 10 sec me) | pakka |
| Trading time (IST) | 00:00–21:59 (entry wale ghante: 0, 2, 3, 6, 7, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21) | achha andaaza |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | SELL entries me 'Close > EMA200' 75.0% (normal 50.6%) [M5] | achha andaaza |
| Filter (andaaza) | SELL entries me 'Close > EMA50' 75.0% (normal 51.0%) [M5] | achha andaaza |
| Lot | Shuru 0.01 (min 0.01, max 0.01) | pakka |
| SL | ≈ 20000.0 points (66.7% trades par SL) | kamzor (kam data) |
| EA khud band | ≈ $2.96 per 0.01 lot profit par (fixed $ target) | kamzor (kam data) |
| Pending order | Market se ≈ 324873.0 points door; M5 pichhli candle high/low se 321873.0 points aage; na lage to ~20.0 ghante me cancel/expire (fill 10.0%) | kamzor (kam data) |
| Risk | Max 1 trade ek saath · sabse bada loss $-2.0 · closed DD $-2.0 | pakka |
| Result | Net $3.91 · jeet 66.7% · PF 2.96 · 0.7 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 44454
Timeframe = M5
EntryRule = M5: 20-candle high/low breakout → BUY, warna SELL
StartLot = 0.01
SLPoints = 20000.0
PendingDistancePoints = 324873.0
PendingExpiryHours = 20.0
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (20 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (20 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (20 entries, trend)
- [H1] Close > EMA100 → SELL, warna BUY — 64.6% (20 entries, ulta (reversal))
- [M5] Close > EMA100 → SELL, warna BUY — 62.5% (20 entries, ulta (reversal))
- [M15] Close > EMA50 → SELL, warna BUY — 62.5% (20 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M5] SELL: Close > EMA200 — entries me 75.0%, normal 50.6%
- [M5] SELL: Close > EMA50 — entries me 75.0%, normal 51.0%
- [M15] SELL: Close > EMA50 — entries me 75.0%, normal 51.1%
**RSI14 entry par:** M5 BUY med 57.3 (40.4–78.8), SELL med 58.0 (31.3–67.3); M15 BUY med 51.5 (33.7–75.3), SELL med 59.7 (34.0–67.5); H1 BUY med 50.9 (30.9–69.0), SELL med 66.2 (38.9–69.0)
**Entries ghante ke hisaab se (IST):** 0:00=2, 2:00=1, 3:00=1, 6:00=1, 7:00=2, 10:00=2, 11:00=1, 12:00=1, 13:00=2, 14:00=1, 16:00=1, 17:00=1, 18:00=1, 19:00=1, 20:00=1, 21:00=1
**Din:** Som=1, Mangal=2, Budh=2, Guru=2, Shukra=3, Shani=7, Ravi=3

Baaki chhote groups / manual trades: 10

_Raw detail: strategy.json_