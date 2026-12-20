# Strategy Scan (MT5) — ***286 (Exness-MT5Real39)
Scan: 2026.12.20 23:53:11 UTC · history 2026.12.12 → 2026.12.20 · 70 trades · balance 166.69 USD

> Ye sab trade history se nikala andaaza hai (EA ka asli code nahi). "pakka" = data se saaf dikh raha, "kamzor" = kam data.

## EA magic 44455 — 20 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | pakka |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 7 / SELL 13 | pakka |
| Entry kab | M15 candle khulte hi (82.4% entries candle ke pehle 10 sec me) | pakka |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Lot | Shuru 0.01 (min 0.01, max 0.01) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $0.87 hote hi band (median $0.87) | kamzor (kam data) |
| SL | ≈ 20000.0 points (45.0% trades par SL) | pakka |
| Trailing / BE | 55.6% SL-close profit me — trailing/breakeven lagta hai (median 2800.0 pts lock) | achha andaaza |
| Pending order | Market se ≈ 147707.0 points door; na lage to ~15.0 ghante me cancel/expire (fill 26.5%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-2.0 · closed DD $-2.22 | pakka |
| Result | Net $10.28 · jeet 80.0% · PF 2.65 · 2.6 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 44455
Timeframe = M15
EntryRule = M5: 20-candle high/low breakout → BUY, warna SELL
StartLot = 0.01
BasketTargetUSD = 0.87
SLPoints = 20000.0
PendingDistancePoints = 147707.0
PendingExpiryHours = 15.0
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (32 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (31 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (17 entries, trend)
- [M5] EMA20 > EMA50 → SELL, warna BUY — 61.8% (34 entries, ulta (reversal))
- [M5] Close > EMA50 → SELL, warna BUY — 61.8% (34 entries, ulta (reversal))
- [M15] Close > EMA20 → SELL, warna BUY — 61.8% (34 entries, ulta (reversal))
**RSI14 entry par:** M5 BUY med 50.0 (18.4–78.8), SELL med 52.9 (23.2–66.1); M15 BUY med 47.3 (23.0–75.3), SELL med 50.9 (19.9–68.0); H1 BUY med 47.0 (21.6–69.0), SELL med 46.6 (34.8–67.6)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=2, 4:00=1, 5:00=3, 7:00=2, 8:00=2, 10:00=3, 11:00=3, 12:00=2, 13:00=1, 14:00=2, 15:00=1, 16:00=2, 17:00=1, 18:00=1, 19:00=1, 20:00=4, 21:00=1, 23:00=1
**Din:** Som=4, Mangal=3, Budh=4, Guru=3, Shukra=5, Shani=9, Ravi=6

## EA magic 222244 — 19 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 5 / SELL 14 | pakka |
| Entry kab | M30 candle khulte hi (86.7% entries candle ke pehle 10 sec me) | pakka |
| Trading time (IST) | 18:00–15:59 (entry wale ghante: 0, 1, 3, 4, 5, 6, 7, 10, 11, 12, 14, 15, 18, 20, 21, 22, 23) | achha andaaza |
| Direction rule (andaaza) | Close > EMA100 → SELL, warna BUY [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | BUY entries me 'Close > EMA50' 11.1% (normal 49.4%) [M5] | achha andaaza |
| Filter (andaaza) | BUY entries me 'Close > EMA200' 11.1% (normal 48.9%) [M5] | achha andaaza |
| Lot | Auto: har $56.0 balance par 0.01 lot | achha andaaza |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $4.68 hote hi band (median $5.13) | kamzor (kam data) |
| TP | ≈ 1000000.0 points (26.3% trades par TP) | achha andaaza |
| SL | ≈ 50000.0 points (26.3% trades par SL) | achha andaaza |
| Pending order | Market se ≈ 86711.0 points door; na lage to ~5.5 ghante me cancel/expire (fill 16.7%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-3.0 · closed DD $-5.11 | pakka |
| Result | Net $25.44 · jeet 68.4% · PF 2.8 · 2.4 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 222244
Timeframe = M30
EntryRule = M5: Close > EMA100 → SELL, warna BUY
RiskBalancePer001 = 56.0
BasketTargetUSD = 4.68
TPPoints = 1000000.0
SLPoints = 50000.0
PendingDistancePoints = 86711.0
PendingExpiryHours = 5.5
```
**Direction rules (top match):**
- [M5] Close > EMA100 → SELL, warna BUY — 100.0% (30 entries, ulta (reversal))
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (23 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (16 entries, trend)
- [M15] RSI14 > 50 → SELL, warna BUY — 97.2% (30 entries, ulta (reversal))
- [M5] Close > EMA20 → SELL, warna BUY — 90.3% (30 entries, ulta (reversal))
- [M15] Close > EMA20 → SELL, warna BUY — 88.9% (30 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M5] BUY: Close > EMA50 — entries me 11.1%, normal 49.4%
- [M5] BUY: Close > EMA200 — entries me 11.1%, normal 48.9%
- [M15] BUY: Close > EMA50 — entries me 11.1%, normal 48.3%
- [M15] BUY: Pichhli candle green — entries me 11.1%, normal 47.9%
- [M15] SELL: Close > EMA50 — entries me 83.3%, normal 48.3%
- [M5] SELL: Close > EMA50 — entries me 83.3%, normal 49.4%
**RSI14 entry par:** M5 BUY med 39.4 (20.2–52.3), SELL med 61.8 (45.2–75.6); M15 BUY med 45.9 (30.0–51.6), SELL med 57.0 (50.2–76.2); H1 BUY med 44.7 (38.1–65.0), SELL med 50.5 (33.0–66.9)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=1, 3:00=2, 4:00=2, 5:00=1, 6:00=1, 7:00=1, 10:00=1, 11:00=1, 12:00=1, 14:00=4, 15:00=2, 18:00=2, 20:00=3, 21:00=3, 22:00=2, 23:00=2
**Din:** Som=4, Mangal=5, Budh=7, Guru=1, Shukra=1, Shani=2, Ravi=10

## EA magic 44447 — 18 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 5 / SELL 13 | pakka |
| Entry kab | M15 candle khulte hi (77.8% entries candle ke pehle 10 sec me) | achha andaaza |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | SELL entries me 'Pichhli candle badi (avg se 1.5x)' 33.3% (normal 12.5%) [M15] | achha andaaza |
| Lot | Shuru 0.01 (min 0.01, max 0.02) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $0.57 hote hi band (median $0.57) | kamzor (kam data) |
| SL | ≈ 20000.0 points (50.0% trades par SL) | achha andaaza |
| Trailing / BE | 66.7% SL-close profit me — trailing/breakeven lagta hai (median 3770.0 pts lock) | achha andaaza |
| Pending order | Market se ≈ 149457.0 points door; na lage to ~15.0 ghante me cancel/expire (fill 25.0%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-2.0 · closed DD $-3.06 | pakka |
| Result | Net $11.53 · jeet 83.3% · PF 3.16 · 2.3 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 44447
Timeframe = M15
EntryRule = M5: 20-candle high/low breakout → BUY, warna SELL
StartLot = 0.01
BasketTargetUSD = 0.57
SLPoints = 20000.0
PendingDistancePoints = 149457.0
PendingExpiryHours = 15.0
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (34 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (34 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (20 entries, trend)
- [M5] EMA20 > EMA50 → SELL, warna BUY — 61.1% (36 entries, ulta (reversal))
- [M5] Pichhli 2 candle green → BUY, warna SELL — 58.3% (36 entries, trend)
- [M15] EMA9 > EMA20 → SELL, warna BUY — 58.3% (36 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M15] SELL: Pichhli candle badi (avg se 1.5x) — entries me 33.3%, normal 12.5%
**RSI14 entry par:** M5 BUY med 50.6 (18.4–78.8), SELL med 50.9 (23.2–67.3); M15 BUY med 47.3 (23.0–75.3), SELL med 50.9 (19.9–68.0); H1 BUY med 47.0 (21.6–69.0), SELL med 49.1 (34.8–69.0)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=3, 3:00=1, 4:00=1, 5:00=3, 7:00=2, 8:00=2, 10:00=3, 11:00=3, 12:00=1, 13:00=3, 14:00=1, 15:00=1, 16:00=2, 17:00=1, 18:00=1, 19:00=1, 20:00=4, 22:00=1, 23:00=1
**Din:** Som=4, Mangal=3, Budh=4, Guru=4, Shukra=5, Shani=9, Ravi=7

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
- [M15] EMA50 > EMA200 → SELL, warna BUY — 62.5% (20 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M5] SELL: Close > EMA200 — entries me 75.0%, normal 50.6%
- [M5] SELL: Close > EMA50 — entries me 75.0%, normal 51.0%
- [M15] SELL: Close > EMA50 — entries me 75.0%, normal 51.1%
**RSI14 entry par:** M5 BUY med 57.3 (40.4–78.8), SELL med 58.0 (31.3–67.3); M15 BUY med 51.5 (33.7–75.3), SELL med 59.7 (34.0–67.5); H1 BUY med 50.9 (30.9–69.0), SELL med 66.2 (38.9–69.0)
**Entries ghante ke hisaab se (IST):** 0:00=2, 2:00=1, 3:00=1, 6:00=1, 7:00=2, 10:00=2, 11:00=1, 12:00=1, 13:00=2, 14:00=1, 16:00=1, 17:00=1, 18:00=1, 19:00=1, 20:00=1, 21:00=1
**Din:** Som=1, Mangal=2, Budh=2, Guru=2, Shukra=3, Shani=7, Ravi=3

Baaki chhote groups / manual trades: 10

_Raw detail: strategy.json_