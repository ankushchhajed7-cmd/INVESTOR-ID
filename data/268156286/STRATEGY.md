# Strategy Scan (MT5) — ***286 (Exness-MT5Real39)
Scan: 2026.12.19 16:27:15 UTC · history 2026.12.12 → 2026.12.19 · 61 trades · balance 164.42 USD

> Ye sab trade history se nikala andaaza hai (EA ka asli code nahi). "pakka" = data se saaf dikh raha, "kamzor" = kam data.

## EA magic 44455 — 17 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 7 / SELL 10 | pakka |
| Entry kab | M5 candle khulte hi (89.3% entries candle ke pehle 10 sec me) | pakka |
| Trading time (IST) | 23:00–20:59 (entry wale ghante: 0, 1, 4, 5, 7, 8, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 23) | achha andaaza |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | BUY entries me 'RSI14 < 30' 26.7% (normal 5.4%) [M15] | achha andaaza |
| Lot | Shuru 0.01 (min 0.01, max 0.01) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $0.87 hote hi band (median $0.87) | kamzor (kam data) |
| SL | ≈ 20000.0 points (47.1% trades par SL) | achha andaaza |
| Trailing / BE | 50.0% SL-close profit me — trailing/breakeven lagta hai (median 3350.0 pts lock) | achha andaaza |
| Pending order | Market se ≈ 153123.0 points door; na lage to ~15.0 ghante me cancel/expire (fill 28.6%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-2.0 · closed DD $-2.22 | pakka |
| Result | Net $8.01 · jeet 76.5% · PF 2.29 · 2.6 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 44455
Timeframe = M5
EntryRule = M5: 20-candle high/low breakout → BUY, warna SELL
StartLot = 0.01
BasketTargetUSD = 0.87
SLPoints = 20000.0
PendingDistancePoints = 153123.0
PendingExpiryHours = 15.0
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (27 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (26 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (14 entries, trend)
- [M5] EMA20 > EMA50 → SELL, warna BUY — 64.1% (28 entries, ulta (reversal))
- [H1] Close > EMA200 → BUY, warna SELL — 62.5% (15 entries, trend)
- [H1] Pichhli 2 candle green → SELL, warna BUY — 62.1% (28 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M15] BUY: RSI14 < 30 — entries me 26.7%, normal 5.4%
**RSI14 entry par:** M5 BUY med 50.0 (18.4–71.2), SELL med 56.7 (24.4–66.1); M15 BUY med 47.0 (23.0–68.0), SELL med 51.6 (19.9–68.0); H1 BUY med 45.3 (21.6–69.0), SELL med 45.6 (34.8–67.6)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=2, 4:00=1, 5:00=3, 7:00=1, 8:00=1, 10:00=3, 11:00=3, 12:00=1, 13:00=1, 14:00=1, 16:00=2, 17:00=1, 18:00=1, 19:00=1, 20:00=4, 23:00=1
**Din:** Som=4, Mangal=3, Budh=4, Guru=3, Shukra=5, Shani=6, Ravi=3

## EA magic 222244 — 16 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 5 / SELL 11 | pakka |
| Entry kab | M30 candle khulte hi (83.3% entries candle ke pehle 10 sec me) | pakka |
| Trading time (IST) | 18:00–15:59 (entry wale ghante: 0, 3, 4, 6, 7, 10, 11, 12, 14, 15, 18, 20, 21, 22, 23) | achha andaaza |
| Direction rule (andaaza) | Close > EMA100 → SELL, warna BUY [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | SELL entries me 'Close > EMA50' 100.0% (normal 43.8%) [M15] | achha andaaza |
| Filter (andaaza) | BUY entries me 'Close > EMA50' 6.7% (normal 43.8%) [M15] | achha andaaza |
| Lot | Shuru 0.02 (min 0.01, max 0.03) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $4.68 hote hi band (median $5.13) | kamzor (kam data) |
| TP | ≈ 1000000.0 points (25.0% trades par TP) | achha andaaza |
| SL | ≈ 50000.0 points (25.0% trades par SL) | achha andaaza |
| Pending order | Market se ≈ 89860.0 points door; na lage to ~4.5 ghante me cancel/expire (fill 16.7%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-3.0 · closed DD $-4.0 | pakka |
| Result | Net $28.2 · jeet 75.0% · PF 4.13 · 2.6 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 222244
Timeframe = M30
EntryRule = M5: Close > EMA100 → SELL, warna BUY
StartLot = 0.02
BasketTargetUSD = 4.68
TPPoints = 1000000.0
SLPoints = 50000.0
PendingDistancePoints = 89860.0
PendingExpiryHours = 4.5
```
**Direction rules (top match):**
- [M5] Close > EMA100 → SELL, warna BUY — 100.0% (24 entries, ulta (reversal))
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (19 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (13 entries, trend)
- [M15] Close > EMA50 → SELL, warna BUY — 96.7% (24 entries, ulta (reversal))
- [M15] RSI14 > 50 → SELL, warna BUY — 96.7% (24 entries, ulta (reversal))
- [M5] Close > EMA20 → SELL, warna BUY — 87.8% (24 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M15] SELL: Close > EMA50 — entries me 100.0%, normal 43.8%
- [M15] BUY: Close > EMA50 — entries me 6.7%, normal 43.8%
- [M5] BUY: Close > EMA200 — entries me 6.7%, normal 43.1%
- [M5] SELL: Close > EMA200 — entries me 77.8%, normal 43.1%
- [M15] BUY: Pichhli candle green — entries me 13.3%, normal 47.5%
- [M5] SELL: Close > EMA50 — entries me 77.8%, normal 45.4%
**RSI14 entry par:** M5 BUY med 40.0 (33.3–52.3), SELL med 58.9 (45.2–75.6); M15 BUY med 45.9 (39.0–51.6), SELL med 57.0 (50.2–76.2); H1 BUY med 43.3 (38.1–57.0), SELL med 52.5 (33.0–66.9)
**Entries ghante ke hisaab se (IST):** 0:00=1, 3:00=2, 4:00=2, 6:00=1, 7:00=1, 10:00=1, 11:00=1, 12:00=1, 14:00=4, 15:00=2, 18:00=1, 20:00=2, 21:00=3, 22:00=1, 23:00=1
**Din:** Som=4, Mangal=5, Budh=6, Guru=1, Shukra=1, Shani=1, Ravi=6

## EA magic 44447 — 15 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 5 / SELL 10 | pakka |
| Entry kab | M5 candle khulte hi (86.7% entries candle ke pehle 10 sec me) | pakka |
| Trading time (IST) | 22:00–20:59 (entry wale ghante: 0, 1, 3, 4, 5, 7, 8, 10, 11, 12, 13, 14, 16, 17, 18, 20, 22, 23) | achha andaaza |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | BUY entries me 'RSI14 < 30' 26.7% (normal 5.6%) [M15] | achha andaaza |
| Filter (andaaza) | SELL entries me 'Pichhli candle badi (avg se 1.5x)' 33.3% (normal 13.2%) [M15] | achha andaaza |
| Lot | Shuru 0.01 (min 0.01, max 0.02) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $0.57 hote hi band (median $0.57) | kamzor (kam data) |
| SL | ≈ 20000.0 points (53.3% trades par SL) | achha andaaza |
| Trailing / BE | 60.0% SL-close profit me — trailing/breakeven lagta hai (median 4500.0 pts lock) | achha andaaza |
| Pending order | Market se ≈ 154923.0 points door; na lage to ~15.0 ghante me cancel/expire (fill 26.7%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-2.0 · closed DD $-3.06 | pakka |
| Result | Net $8.77 · jeet 86.7% · PF 3.19 · 2.5 trade/din | pakka |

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
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (28 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (28 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (16 entries, trend)
- [M5] EMA20 > EMA50 → SELL, warna BUY — 63.3% (30 entries, ulta (reversal))
- [M15] EMA9 > EMA20 → SELL, warna BUY — 60.0% (30 entries, ulta (reversal))
- [M5] EMA9 > EMA20 → SELL, warna BUY — 56.7% (30 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M15] BUY: RSI14 < 30 — entries me 26.7%, normal 5.6%
- [M15] SELL: Pichhli candle badi (avg se 1.5x) — entries me 33.3%, normal 13.2%
**RSI14 entry par:** M5 BUY med 50.0 (18.4–78.8), SELL med 51.7 (24.4–67.3); M15 BUY med 47.0 (23.0–75.3), SELL med 50.2 (19.9–68.0); H1 BUY med 45.3 (21.6–67.6), SELL med 49.0 (34.8–69.0)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=2, 3:00=1, 4:00=1, 5:00=3, 7:00=2, 8:00=1, 10:00=2, 11:00=3, 12:00=1, 13:00=2, 14:00=1, 16:00=2, 17:00=1, 18:00=1, 20:00=4, 22:00=1, 23:00=1
**Din:** Som=4, Mangal=3, Budh=4, Guru=4, Shukra=5, Shani=6, Ravi=4

## EA magic 44454 — 3 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | kamzor (kam data) |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 1 / SELL 2 | pakka |
| Entry kab | M5 candle khulte hi (82.4% entries candle ke pehle 10 sec me) | achha andaaza |
| Trading time (IST) | 00:00–21:59 (entry wale ghante: 0, 2, 3, 6, 7, 10, 11, 12, 13, 14, 17, 18, 20, 21) | achha andaaza |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | achha andaaza |
| Lot | Shuru 0.01 (min 0.01, max 0.01) | pakka |
| SL | ≈ 20000.0 points (66.7% trades par SL) | kamzor (kam data) |
| EA khud band | ≈ $2.96 per 0.01 lot profit par (fixed $ target) | kamzor (kam data) |
| Pending order | Market se ≈ 316054.0 points door; M5 pichhli candle high/low se 313443.0 points aage; na lage to ~20.0 ghante me cancel/expire (fill 11.8%) | kamzor (kam data) |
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
PendingDistancePoints = 316054.0
PendingExpiryHours = 20.0
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (17 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (17 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (17 entries, trend)
- [M15] Pichhli 2 candle green → BUY, warna SELL — 64.4% (17 entries, trend)
- [H1] Close > EMA100 → SELL, warna BUY — 61.4% (17 entries, ulta (reversal))
- [M5] Close > EMA100 → SELL, warna BUY — 60.6% (17 entries, ulta (reversal))
**RSI14 entry par:** M5 BUY med 56.7 (40.4–78.8), SELL med 55.3 (31.3–67.3); M15 BUY med 50.9 (33.7–75.3), SELL med 58.8 (34.0–67.5); H1 BUY med 49.9 (30.9–64.2), SELL med 56.9 (38.9–69.0)
**Entries ghante ke hisaab se (IST):** 0:00=2, 2:00=1, 3:00=1, 6:00=1, 7:00=2, 10:00=2, 11:00=1, 12:00=1, 13:00=1, 14:00=1, 17:00=1, 18:00=1, 20:00=1, 21:00=1
**Din:** Som=1, Mangal=2, Budh=2, Guru=2, Shukra=3, Shani=4, Ravi=3

Baaki chhote groups / manual trades: 10

_Raw detail: strategy.json_