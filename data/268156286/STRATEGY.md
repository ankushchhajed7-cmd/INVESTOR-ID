# Strategy Scan (MT5) — ***286 (Exness-MT5Real39)
Scan: 2027.01.02 15:43:50 UTC · history 2026.12.12 → 2027.01.01 · 143 trades · balance 0.0 USD

> Ye sab trade history se nikala andaaza hai (EA ka asli code nahi). "pakka" = data se saaf dikh raha, "kamzor" = kam data.

## EA magic 222244 — 20 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | pakka |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 5 / SELL 15 | pakka |
| Entry kab | M30 candle khulte hi (88.6% entries candle ke pehle 10 sec me) | pakka |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | Close > EMA100 → SELL, warna BUY [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | BUY entries me 'Pichhli candle green' 9.5% (normal 47.7%) [M15] | achha andaaza |
| Filter (andaaza) | BUY entries me 'Close > EMA200' 9.5% (normal 47.2%) [M5] | achha andaaza |
| Lot | Auto: har $56.0 balance par 0.01 lot | achha andaaza |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $4.68 hote hi band (median $5.13) | kamzor (kam data) |
| TP | ≈ 1000000.0 points (30.0% trades par TP) | pakka |
| SL | ≈ 50000.0 points (30.0% trades par SL) | pakka |
| Pending order | Market se ≈ 88277.0 points door; na lage to ~6.5 ghante me cancel/expire (fill 17.1%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-3.0 · closed DD $-8.11 | pakka |
| Result | Net $22.44 · jeet 65.0% · PF 2.31 · 2.4 trade/din | pakka |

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
PendingDistancePoints = 88277.0
PendingExpiryHours = 6.5
```
**Direction rules (top match):**
- [M5] Close > EMA100 → SELL, warna BUY — 100.0% (35 entries, ulta (reversal))
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (28 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (20 entries, trend)
- [M15] RSI14 > 50 → SELL, warna BUY — 97.6% (35 entries, ulta (reversal))
- [M15] Close > EMA20 → SELL, warna BUY — 88.1% (35 entries, ulta (reversal))
- [M5] Close > EMA20 → SELL, warna BUY — 85.7% (35 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M15] BUY: Pichhli candle green — entries me 9.5%, normal 47.7%
- [M5] BUY: Close > EMA200 — entries me 9.5%, normal 47.2%
- [M5] SELL: Close > EMA50 — entries me 85.7%, normal 48.6%
- [M15] BUY: Close > EMA50 — entries me 9.5%, normal 46.5%
- [M5] BUY: Close > EMA50 — entries me 14.3%, normal 48.6%
- [M15] SELL: Close > EMA50 — entries me 78.6%, normal 46.5%
**RSI14 entry par:** M5 BUY med 38.8 (20.2–52.3), SELL med 61.8 (45.2–75.6); M15 BUY med 45.8 (30.0–51.6), SELL med 57.0 (50.2–76.2); H1 BUY med 45.3 (38.1–65.0), SELL med 50.5 (33.0–67.6)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=1, 2:00=1, 3:00=2, 4:00=2, 5:00=1, 6:00=1, 7:00=1, 10:00=2, 11:00=1, 12:00=1, 13:00=1, 14:00=5, 15:00=2, 18:00=3, 20:00=3, 21:00=3, 22:00=2, 23:00=2
**Din:** Som=6, Mangal=5, Budh=7, Guru=1, Shukra=1, Shani=3, Ravi=12

## EA magic 44455 — 20 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | pakka |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 7 / SELL 13 | pakka |
| Entry kab | M15 candle khulte hi (84.2% entries candle ke pehle 10 sec me) | pakka |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Lot | Shuru 0.01 (min 0.01, max 0.01) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $0.87 hote hi band (median $0.87) | kamzor (kam data) |
| SL | ≈ 20000.0 points (45.0% trades par SL) | pakka |
| Trailing / BE | 55.6% SL-close profit me — trailing/breakeven lagta hai (median 2800.0 pts lock) | achha andaaza |
| Pending order | Market se ≈ 147746.0 points door; na lage to ~15.0 ghante me cancel/expire (fill 23.7%) | kamzor (kam data) |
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
PendingDistancePoints = 147746.0
PendingExpiryHours = 15.0
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (36 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (35 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (20 entries, trend)
- [M5] Close > EMA50 → SELL, warna BUY — 60.6% (38 entries, ulta (reversal))
- [M5] EMA20 > EMA50 → SELL, warna BUY — 60.6% (38 entries, ulta (reversal))
- [M15] Close > EMA20 → SELL, warna BUY — 60.6% (38 entries, ulta (reversal))
**RSI14 entry par:** M5 BUY med 50.0 (18.4–78.8), SELL med 52.9 (23.2–66.1); M15 BUY med 47.3 (23.0–75.3), SELL med 50.9 (19.9–68.0); H1 BUY med 47.0 (21.6–69.0), SELL med 46.6 (34.8–67.6)
**Entries ghante ke hisaab se (IST):** 0:00=3, 1:00=2, 4:00=1, 5:00=3, 7:00=2, 8:00=2, 10:00=3, 11:00=3, 12:00=2, 13:00=1, 14:00=2, 15:00=3, 16:00=2, 17:00=1, 18:00=1, 19:00=1, 20:00=4, 21:00=1, 23:00=1
**Din:** Som=6, Mangal=3, Budh=4, Guru=3, Shukra=5, Shani=9, Ravi=8

## EA magic 44447 — 18 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 5 / SELL 13 | pakka |
| Entry kab | M15 candle khulte hi (80.0% entries candle ke pehle 10 sec me) | pakka |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Lot | Shuru 0.01 (min 0.01, max 0.02) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $0.57 hote hi band (median $0.57) | kamzor (kam data) |
| SL | ≈ 20000.0 points (50.0% trades par SL) | achha andaaza |
| Trailing / BE | 66.7% SL-close profit me — trailing/breakeven lagta hai (median 3770.0 pts lock) | achha andaaza |
| Pending order | Market se ≈ 149546.0 points door; na lage to ~15.0 ghante me cancel/expire (fill 22.5%) | kamzor (kam data) |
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
PendingDistancePoints = 149546.0
PendingExpiryHours = 15.0
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (38 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (38 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (23 entries, trend)
- [M5] EMA20 > EMA50 → SELL, warna BUY — 60.0% (40 entries, ulta (reversal))
- [M5] Pichhli 2 candle green → BUY, warna SELL — 57.5% (40 entries, trend)
- [M15] Pichhli candle green → BUY, warna SELL — 57.5% (40 entries, trend)
**RSI14 entry par:** M5 BUY med 50.6 (18.4–78.8), SELL med 50.9 (23.2–67.3); M15 BUY med 47.3 (23.0–75.3), SELL med 50.9 (19.9–68.0); H1 BUY med 47.0 (21.6–69.0), SELL med 49.1 (34.8–69.0)
**Entries ghante ke hisaab se (IST):** 0:00=3, 1:00=3, 3:00=1, 4:00=1, 5:00=3, 7:00=2, 8:00=2, 10:00=3, 11:00=3, 12:00=1, 13:00=3, 14:00=1, 15:00=3, 16:00=2, 17:00=1, 18:00=1, 19:00=1, 20:00=4, 22:00=1, 23:00=1
**Din:** Som=6, Mangal=3, Budh=4, Guru=4, Shukra=5, Shani=9, Ravi=9

## EA magic 985127 — 17 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (SELL STOP, BUY STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 7 / SELL 10 | pakka |
| Entry kab | M30 candle khulte hi (100.0% entries candle ke pehle 10 sec me) | pakka |
| Trading time (IST) | 11:00–05:59 (entry wale ghante: 0, 1, 2, 3, 5, 11, 12, 15, 16, 18, 19, 20, 22, 23) | achha andaaza |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | BUY entries me 'Close > EMA50' 8.3% (normal 50.2%) [M5] | achha andaaza |
| Filter (andaaza) | BUY entries me 'Pichhli candle green' 8.3% (normal 48.4%) [M15] | achha andaaza |
| Lot | Shuru 0.04 (min 0.04, max 0.04) | pakka |
| TP | ≈ 1000000.0 points (64.7% trades par TP) | achha andaaza |
| SL | ≈ 50000.0 points (64.7% trades par SL) | achha andaaza |
| Pending order | Market se ≈ 57608.0 points door; na lage to ~3.5 ghante me cancel/expire (fill 42.3%) | kamzor (kam data) |
| Risk | Max 1 trade ek saath · sabse bada loss $-20.0 · closed DD $-24.7 | pakka |
| Result | Net $34.73 · jeet 76.5% · PF 2.1 · 3.1 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 985127
Timeframe = M30
EntryRule = M5: 20-candle high/low breakout → BUY, warna SELL
StartLot = 0.04
TPPoints = 1000000.0
SLPoints = 50000.0
PendingDistancePoints = 57608.0
PendingExpiryHours = 3.5
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (20 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (12 entries, trend)
- [M5] Close > EMA100 → SELL, warna BUY — 95.8% (26 entries, ulta (reversal))
- [M15] RSI14 > 50 → SELL, warna BUY — 88.7% (26 entries, ulta (reversal))
- [M15] Pichhli 2 candle green → SELL, warna BUY — 85.7% (26 entries, ulta (reversal))
- [M5] Close > EMA20 → SELL, warna BUY — 85.1% (26 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M5] BUY: Close > EMA50 — entries me 8.3%, normal 50.2%
- [M15] BUY: Pichhli candle green — entries me 8.3%, normal 48.4%
- [M5] SELL: Close > EMA50 — entries me 78.6%, normal 50.2%
- [H1] SELL: Pichhli candle green — entries me 71.4%, normal 47.9%
- [M15] SELL: Pichhli candle green — entries me 71.4%, normal 48.4%
- [H1] BUY: Pichhli candle green — entries me 25.0%, normal 47.9%
**RSI14 entry par:** M5 BUY med 36.9 (22.7–52.1), SELL med 59.2 (42.7–72.0); M15 BUY med 45.4 (34.8–52.5), SELL med 55.0 (47.7–66.4); H1 BUY med 51.6 (42.0–66.2), SELL med 46.0 (36.9–64.1)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=1, 2:00=1, 3:00=2, 5:00=2, 11:00=1, 12:00=3, 15:00=2, 16:00=2, 18:00=1, 19:00=5, 20:00=1, 22:00=2, 23:00=2
**Din:** Som=5, Mangal=3, Budh=3, Guru=4, Shukra=5, Shani=2, Ravi=4

Baaki chhote groups / manual trades: 68

_Raw detail: strategy.json_