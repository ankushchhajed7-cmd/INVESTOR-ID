# Strategy Scan (MT5) — ***286 (Exness-MT5Real39)
Scan: 2026.12.20 08:44:00 UTC · history 2026.12.12 → 2026.12.20 · 64 trades · balance 172.03 USD

> Ye sab trade history se nikala andaaza hai (EA ka asli code nahi). "pakka" = data se saaf dikh raha, "kamzor" = kam data.

## EA magic 44455 — 18 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 7 / SELL 11 | pakka |
| Entry kab | M5 candle khulte hi (90.3% entries candle ke pehle 10 sec me) | pakka |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Lot | Shuru 0.01 (min 0.01, max 0.01) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $0.87 hote hi band (median $0.87) | kamzor (kam data) |
| SL | ≈ 20000.0 points (44.4% trades par SL) | achha andaaza |
| Trailing / BE | 50.0% SL-close profit me — trailing/breakeven lagta hai (median 3350.0 pts lock) | achha andaaza |
| Pending order | Market se ≈ 147877.0 points door; na lage to ~15.0 ghante me cancel/expire (fill 25.8%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-2.0 · closed DD $-2.22 | pakka |
| Result | Net $9.77 · jeet 77.8% · PF 2.57 · 2.6 trade/din | pakka |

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
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (29 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (28 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (16 entries, trend)
- [H1] Close > EMA200 → BUY, warna SELL — 63.7% (18 entries, trend)
- [M5] Close > EMA50 → SELL, warna BUY — 61.6% (31 entries, ulta (reversal))
- [M5] EMA20 > EMA50 → SELL, warna BUY — 61.6% (31 entries, ulta (reversal))
**RSI14 entry par:** M5 BUY med 50.0 (18.4–78.8), SELL med 54.2 (24.4–66.1); M15 BUY med 47.5 (23.0–75.3), SELL med 53.8 (19.9–68.0); H1 BUY med 48.6 (21.6–69.0), SELL med 47.4 (34.8–67.6)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=2, 4:00=1, 5:00=3, 7:00=2, 8:00=1, 10:00=3, 11:00=3, 12:00=1, 13:00=1, 14:00=1, 15:00=1, 16:00=2, 17:00=1, 18:00=1, 19:00=1, 20:00=4, 21:00=1, 23:00=1
**Din:** Som=4, Mangal=3, Budh=4, Guru=3, Shukra=5, Shani=9, Ravi=3

## EA magic 222244 — 17 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 5 / SELL 12 | pakka |
| Entry kab | M30 candle khulte hi (84.6% entries candle ke pehle 10 sec me) | pakka |
| Trading time (IST) | 18:00–15:59 (entry wale ghante: 0, 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 18, 20, 21, 22, 23) | achha andaaza |
| Direction rule (andaaza) | Close > EMA100 → SELL, warna BUY [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | BUY entries me 'Close > EMA50' 6.2% (normal 51.6%) [M15] | achha andaaza |
| Filter (andaaza) | BUY entries me 'Close > EMA200' 6.2% (normal 51.3%) [M5] | achha andaaza |
| Lot | Shuru 0.02 (min 0.01, max 0.03) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $4.68 hote hi band (median $5.13) | kamzor (kam data) |
| TP | ≈ 1000000.0 points (23.5% trades par TP) | achha andaaza |
| SL | ≈ 50000.0 points (23.5% trades par SL) | achha andaaza |
| Pending order | Market se ≈ 89860.0 points door; na lage to ~5.2 ghante me cancel/expire (fill 15.4%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-3.0 · closed DD $-4.0 | pakka |
| Result | Net $30.55 · jeet 76.5% · PF 4.39 · 2.4 trade/din | pakka |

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
PendingExpiryHours = 5.2
```
**Direction rules (top match):**
- [M5] Close > EMA100 → SELL, warna BUY — 100.0% (26 entries, ulta (reversal))
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (20 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (14 entries, trend)
- [M15] RSI14 > 50 → SELL, warna BUY — 96.9% (26 entries, ulta (reversal))
- [M15] Close > EMA50 → SELL, warna BUY — 91.9% (26 entries, ulta (reversal))
- [M5] Close > EMA20 → SELL, warna BUY — 88.8% (26 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M15] BUY: Close > EMA50 — entries me 6.2%, normal 51.6%
- [M5] BUY: Close > EMA200 — entries me 6.2%, normal 51.3%
- [M5] BUY: Close > EMA50 — entries me 12.5%, normal 50.9%
- [M15] SELL: Close > EMA50 — entries me 90.0%, normal 51.6%
- [M15] BUY: Pichhli candle green — entries me 12.5%, normal 48.0%
- [M5] SELL: Close > EMA50 — entries me 80.0%, normal 50.9%
**RSI14 entry par:** M5 BUY med 39.4 (20.2–52.3), SELL med 60.7 (45.2–75.6); M15 BUY med 45.9 (30.0–51.6), SELL med 57.5 (50.2–76.2); H1 BUY med 43.3 (38.1–65.0), SELL med 50.6 (33.0–66.9)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=1, 3:00=2, 4:00=2, 6:00=1, 7:00=1, 10:00=1, 11:00=1, 12:00=1, 14:00=4, 15:00=2, 18:00=1, 20:00=2, 21:00=3, 22:00=1, 23:00=2
**Din:** Som=4, Mangal=5, Budh=7, Guru=1, Shukra=1, Shani=2, Ravi=6

## EA magic 44447 — 16 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | achha andaaza |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 5 / SELL 11 | pakka |
| Entry kab | M5 candle khulte hi (84.8% entries candle ke pehle 10 sec me) | pakka |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Lot | Shuru 0.01 (min 0.01, max 0.02) | pakka |
| Basket exit | Basket ek saath band (100.0%) — basket profit ≈ $0.57 hote hi band (median $0.57) | kamzor (kam data) |
| SL | ≈ 20000.0 points (50.0% trades par SL) | achha andaaza |
| Trailing / BE | 60.0% SL-close profit me — trailing/breakeven lagta hai (median 4500.0 pts lock) | achha andaaza |
| Pending order | Market se ≈ 149677.0 points door; na lage to ~15.0 ghante me cancel/expire (fill 24.2%) | kamzor (kam data) |
| Risk | Max 2 trade ek saath · sabse bada loss $-2.0 · closed DD $-3.06 | pakka |
| Result | Net $12.27 · jeet 87.5% · PF 4.07 · 2.3 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = BTCUSDm
Magic = 44447
Timeframe = M5
EntryRule = M5: 20-candle high/low breakout → BUY, warna SELL
StartLot = 0.01
BasketTargetUSD = 0.57
SLPoints = 20000.0
PendingDistancePoints = 149677.0
PendingExpiryHours = 15.0
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (31 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (31 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (18 entries, trend)
- [M5] EMA20 > EMA50 → SELL, warna BUY — 60.7% (33 entries, ulta (reversal))
- [M5] Pichhli 2 candle green → BUY, warna SELL — 58.5% (33 entries, trend)
- [M15] EMA9 > EMA20 → SELL, warna BUY — 57.5% (33 entries, ulta (reversal))
**RSI14 entry par:** M5 BUY med 51.3 (18.4–78.8), SELL med 50.9 (24.4–67.3); M15 BUY med 47.5 (23.0–75.3), SELL med 50.9 (19.9–68.0); H1 BUY med 48.6 (21.6–69.0), SELL med 49.1 (34.8–69.0)
**Entries ghante ke hisaab se (IST):** 0:00=1, 1:00=2, 3:00=1, 4:00=1, 5:00=3, 7:00=2, 8:00=1, 10:00=2, 11:00=3, 12:00=1, 13:00=3, 14:00=1, 15:00=1, 16:00=2, 17:00=1, 18:00=1, 19:00=1, 20:00=4, 22:00=1, 23:00=1
**Din:** Som=4, Mangal=3, Budh=4, Guru=4, Shukra=5, Shani=9, Ravi=4

## EA magic 44454 — 3 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Pending order (BUY STOP, SELL STOP) | kamzor (kam data) |
| Symbol | BTCUSDm (100% trades) | pakka |
| Direction | BUY 1 / SELL 2 | pakka |
| Entry kab | M5 candle khulte hi (78.9% entries candle ke pehle 10 sec me) | achha andaaza |
| Trading time (IST) | 00:00–21:59 (entry wale ghante: 0, 2, 3, 6, 7, 10, 11, 12, 13, 14, 16, 17, 18, 20, 21) | achha andaaza |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | achha andaaza |
| Filter (andaaza) | SELL entries me 'Close > EMA200' 71.4% (normal 49.7%) [M5] | kamzor (kam data) |
| Filter (andaaza) | SELL entries me 'Close > EMA50' 71.4% (normal 50.2%) [M5] | kamzor (kam data) |
| Lot | Shuru 0.01 (min 0.01, max 0.01) | pakka |
| SL | ≈ 20000.0 points (66.7% trades par SL) | kamzor (kam data) |
| EA khud band | ≈ $2.96 per 0.01 lot profit par (fixed $ target) | kamzor (kam data) |
| Pending order | Market se ≈ 316054.0 points door; M5 pichhli candle high/low se 313443.0 points aage; na lage to ~20.0 ghante me cancel/expire (fill 10.5%) | kamzor (kam data) |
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
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (19 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (19 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 100.0% (19 entries, trend)
- [H1] Close > EMA100 → SELL, warna BUY — 61.9% (19 entries, ulta (reversal))
- [M5] Close > EMA100 → SELL, warna BUY — 60.7% (19 entries, ulta (reversal))
- [M15] EMA50 > EMA200 → SELL, warna BUY — 60.7% (19 entries, ulta (reversal))
**Filters (entries vs normal market):**
- [M5] SELL: Close > EMA200 — entries me 71.4%, normal 49.7%
- [M5] SELL: Close > EMA50 — entries me 71.4%, normal 50.2%
- [M15] SELL: Close > EMA50 — entries me 71.4%, normal 50.3%
**RSI14 entry par:** M5 BUY med 57.3 (40.4–78.8), SELL med 55.9 (31.3–67.3); M15 BUY med 51.5 (33.7–75.3), SELL med 58.8 (34.0–67.5); H1 BUY med 50.9 (30.9–69.0), SELL med 65.2 (38.9–69.0)
**Entries ghante ke hisaab se (IST):** 0:00=2, 2:00=1, 3:00=1, 6:00=1, 7:00=2, 10:00=2, 11:00=1, 12:00=1, 13:00=2, 14:00=1, 16:00=1, 17:00=1, 18:00=1, 20:00=1, 21:00=1
**Din:** Som=1, Mangal=2, Budh=2, Guru=2, Shukra=3, Shani=6, Ravi=3

Baaki chhote groups / manual trades: 10

_Raw detail: strategy.json_