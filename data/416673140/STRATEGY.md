# Strategy Scan (MT5) — ***140 (Exness-MT5Trial14)
Scan: 2026.12.23 08:32:06 UTC · history 2026.12.04 → 2026.12.23 · 2281 trades · balance 15645.38 USD

> Ye sab trade history se nikala andaaza hai (EA ka asli code nahi). "pakka" = data se saaf dikh raha, "kamzor" = kam data.

## EA magic 123456789 — 1267 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Grid / averaging + Martingale (lot × 2.0) | pakka |
| Symbol | XAUUSD (100% trades) | pakka |
| Direction | BUY 637 / SELL 630 | pakka |
| Entry kab | Candle open se nahi — tick par / beech me (price level ya condition par) | achha andaaza |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | 20-candle high/low breakout → SELL, warna BUY [M15] — 71.8% entries se match | achha andaaza |
| Lot | Shuru 0.01 (min 0.01, max 0.08) | pakka |
| Grid gap | ≈ 1662.0 points (ghaate me add, 99.8% adverse) — har add ~3.0 min baad | kamzor (kam data) |
| Lot badhna | × 2.0 har level | pakka |
| Max levels | 10 (avg 1.8) | pakka |
| Basket exit | Basket ek saath band (87.0%) — profit median $7.02 | pakka |
| SL | SL nahi lagta (0%) — risk zyada | pakka |
| Trailing / BE | 79.4% SL-close profit me — trailing/breakeven lagta hai (median 1543.0 pts lock) | achha andaaza |
| Risk | Max 4 trade ek saath · sabse bada loss $-462.78 · closed DD $-2564.53 | pakka |
| Result | Net $-1170.81 · jeet 68.9% · PF 0.84 · 66.8 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = XAUUSD
Magic = 123456789
EntryRule = M15: 20-candle high/low breakout → SELL, warna BUY
StartLot = 0.01
GridGapPoints = 1662.0
LotMultiplier = 2.0
MaxLevels = 10
```
**Direction rules (top match):**
- [M15] 20-candle high/low breakout → SELL, warna BUY — 71.8% (31 entries, ulta (reversal))
- [M5] 20-candle high/low breakout → SELL, warna BUY — 68.3% (29 entries, ulta (reversal))
- [H1] 20-candle high/low breakout → SELL, warna BUY — 64.1% (37 entries, ulta (reversal))
- [M5] EMA9 > EMA20 → SELL, warna BUY — 54.3% (685 entries, ulta (reversal))
- [M5] Close > EMA20 → SELL, warna BUY — 53.7% (685 entries, ulta (reversal))
- [M5] RSI14 > 50 → SELL, warna BUY — 53.3% (685 entries, ulta (reversal))
**RSI14 entry par:** M5 BUY med 48.2 (21.0–80.6), SELL med 49.8 (23.5–78.0); M15 BUY med 45.8 (18.4–80.3), SELL med 47.8 (18.4–79.2); H1 BUY med 48.0 (24.2–74.3), SELL med 48.1 (24.1–74.3)
**Entries ghante ke hisaab se (IST):** 0:00=16, 1:00=18, 2:00=13, 3:00=3, 4:00=9, 5:00=30, 6:00=26, 7:00=31, 8:00=21, 9:00=17, 10:00=29, 11:00=47, 12:00=35, 13:00=32, 14:00=33, 15:00=15, 16:00=43, 17:00=33, 18:00=44, 19:00=52, 20:00=53, 21:00=31, 22:00=26, 23:00=28
**Din:** Som=174, Mangal=139, Budh=109, Guru=124, Shukra=139

## EA magic 123456791 — 545 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Grid / averaging | pakka |
| Symbol | XAUUSD (100% trades) | pakka |
| Direction | BUY 0 / SELL 545 | pakka |
| Entry kab | Candle open se nahi — tick par / beech me (price level ya condition par) | achha andaaza |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Filter (andaaza) | SELL entries me 'Pichhli candle green' 13.5% (normal 49.6%) [M5] | achha andaaza |
| Filter (andaaza) | SELL entries me 'Close > EMA50' 8.1% (normal 43.4%) [M5] | achha andaaza |
| Note | Lagbhag ek hi side (BUY 0 / SELL 111) — direction rule nahi, filters dekho |  |
| Lot | Shuru 0.01 (min 0.01, max 5.73) | pakka |
| Grid gap | ≈ 1858.0 points (ghaate me add, 78.3% adverse) — har add ~4.0 min baad | kamzor (kam data) |
| Max levels | 21 (avg 4.9) | pakka |
| SL | SL nahi lagta (0%) — risk zyada | pakka |
| Trailing / BE | 98.4% SL-close profit me — trailing/breakeven lagta hai (median 2569.0 pts lock) | achha andaaza |
| Risk | Max 14 trade ek saath · sabse bada loss $-929.9 · closed DD $-1330.03 | pakka |
| Result | Net $5959.89 · jeet 73.6% · PF 2.23 · 29.4 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = XAUUSD
Magic = 123456791
StartLot = 0.01
GridGapPoints = 1858.0
MaxLevels = 21
```
**Filters (entries vs normal market):**
- [M5] SELL: Pichhli candle green — entries me 13.5%, normal 49.6%
- [M5] SELL: Close > EMA50 — entries me 8.1%, normal 43.4%
- [M15] SELL: Pichhli candle green — entries me 21.6%, normal 47.6%
**RSI14 entry par:** M5 SELL med 35.8 (21.8–54.6); M15 SELL med 39.9 (20.3–67.0); H1 SELL med 46.4 (24.2–74.3)
**Entries ghante ke hisaab se (IST):** 0:00=4, 1:00=6, 2:00=8, 3:00=2, 4:00=3, 5:00=8, 6:00=3, 7:00=6, 8:00=9, 9:00=6, 10:00=2, 11:00=3, 12:00=3, 13:00=4, 14:00=2, 15:00=4, 17:00=5, 18:00=6, 19:00=8, 20:00=7, 21:00=6, 22:00=4, 23:00=2
**Din:** Som=30, Mangal=25, Budh=6, Guru=28, Shukra=22

## EA magic 123456790 — 388 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Grid / averaging | pakka |
| Symbol | XAUUSD (100% trades) | pakka |
| Direction | BUY 388 / SELL 0 | pakka |
| Entry kab | Candle open se nahi — tick par / beech me (price level ya condition par) | achha andaaza |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Filter (andaaza) | BUY entries me 'Close > EMA50' 89.2% (normal 44.2%) [M5] | achha andaaza |
| Filter (andaaza) | BUY entries me 'Pichhli candle green' 81.1% (normal 49.4%) [M5] | achha andaaza |
| Note | Lagbhag ek hi side (BUY 74 / SELL 0) — direction rule nahi, filters dekho |  |
| Lot | Shuru 0.01 (min 0.01, max 1.89) | pakka |
| Grid gap | ≈ 1869.0 points (ghaate me add, 77.7% adverse) — har add ~3.0 min baad | kamzor (kam data) |
| Max levels | 16 (avg 5.2) | pakka |
| SL | SL nahi lagta (0%) — risk zyada | pakka |
| Trailing / BE | 100.0% SL-close profit me — trailing/breakeven lagta hai (median 2758.0 pts lock) | achha andaaza |
| Risk | Max 15 trade ek saath · sabse bada loss $-293.89 · closed DD $-514.83 | pakka |
| Result | Net $4930.55 · jeet 68.2% · PF 2.71 · 20.5 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = XAUUSD
Magic = 123456790
StartLot = 0.01
GridGapPoints = 1869.0
MaxLevels = 16
```
**Filters (entries vs normal market):**
- [M5] BUY: Close > EMA50 — entries me 89.2%, normal 44.2%
- [M5] BUY: Pichhli candle green — entries me 81.1%, normal 49.4%
- [M15] BUY: Pichhli candle green — entries me 78.4%, normal 47.4%
- [H1] BUY: Pichhli candle green — entries me 75.7%, normal 47.5%
- [M5] BUY: RSI14 > 70 — entries me 31.1%, normal 4.7%
- [M5] BUY: Close > EMA200 — entries me 67.6%, normal 44.3%
**RSI14 entry par:** M5 BUY med 65.0 (41.2–87.1); M15 BUY med 60.3 (27.8–80.6); H1 BUY med 48.3 (32.2–72.0)
**Entries ghante ke hisaab se (IST):** 0:00=2, 1:00=2, 2:00=1, 3:00=1, 4:00=6, 5:00=3, 6:00=1, 7:00=3, 8:00=3, 9:00=3, 10:00=3, 11:00=2, 12:00=4, 13:00=8, 14:00=4, 15:00=8, 16:00=1, 17:00=5, 18:00=3, 19:00=2, 20:00=2, 21:00=2, 22:00=3, 23:00=2
**Din:** Som=11, Mangal=11, Budh=17, Guru=10, Shukra=20, Ravi=5

## EA magic 123456792 — 81 trades
| Cheez | Kya mila | Bharosa |
|---|---|---|
| EA type | Single trade (ek signal = ek trade) | pakka |
| Symbol | XAUUSD (100% trades) | pakka |
| Direction | BUY 36 / SELL 45 | pakka |
| Entry kab | Candle open se nahi — tick par / beech me (price level ya condition par) | achha andaaza |
| Trading time | Lagbhag poore din (koi time filter nahi dikhta) | kamzor (kam data) |
| Direction rule (andaaza) | 20-candle high/low breakout → BUY, warna SELL [M5] — 100.0% entries se match | pakka |
| Filter (andaaza) | SELL entries me 'Pichhli candle green' 8.9% (normal 49.5%) [M5] | achha andaaza |
| Filter (andaaza) | BUY entries me 'Close > EMA50' 80.6% (normal 43.9%) [M5] | achha andaaza |
| Lot | Shuru 0.15 (min 0.01, max 0.22) | pakka |
| SL | SL nahi lagta (0%) — risk zyada | pakka |
| Risk | Max 1 trade ek saath · sabse bada loss $-483.17 · closed DD $-1410.17 | pakka |
| Result | Net $925.75 · jeet 56.2% · PF 1.22 · 4.3 trade/din | pakka |

**Clone EA ke liye inputs (andaaza):**
```
Symbol = XAUUSD
Magic = 123456792
EntryRule = M5: 20-candle high/low breakout → BUY, warna SELL
StartLot = 0.15
```
**Direction rules (top match):**
- [M5] 20-candle high/low breakout → BUY, warna SELL — 100.0% (22 entries, trend)
- [M15] 20-candle high/low breakout → BUY, warna SELL — 100.0% (21 entries, trend)
- [M5] Close > EMA20 → BUY, warna SELL — 90.6% (81 entries, trend)
- [M5] Pichhli candle green → BUY, warna SELL — 87.2% (81 entries, trend)
- [H1] 20-candle high/low breakout → BUY, warna SELL — 85.7% (14 entries, trend)
- [M5] RSI14 > 50 → BUY, warna SELL — 85.6% (81 entries, trend)
**Filters (entries vs normal market):**
- [M5] SELL: Pichhli candle green — entries me 8.9%, normal 49.5%
- [M5] BUY: Close > EMA50 — entries me 80.6%, normal 43.9%
- [M5] BUY: Pichhli candle green — entries me 83.3%, normal 49.5%
- [M15] SELL: Pichhli candle green — entries me 22.2%, normal 47.4%
- [M5] SELL: Close > EMA50 — entries me 20.0%, normal 43.9%
- [M15] BUY: Pichhli candle green — entries me 69.4%, normal 47.4%
**RSI14 entry par:** M5 BUY med 62.2 (24.7–79.2), SELL med 41.4 (22.1–71.3); M15 BUY med 55.4 (27.8–80.6), SELL med 43.5 (24.8–67.0); H1 BUY med 48.8 (32.2–72.0), SELL med 48.0 (24.1–74.3)
**Entries ghante ke hisaab se (IST):** 0:00=6, 1:00=3, 2:00=3, 3:00=2, 4:00=3, 5:00=3, 6:00=2, 7:00=3, 8:00=4, 9:00=3, 10:00=3, 11:00=3, 12:00=2, 13:00=6, 14:00=6, 15:00=4, 16:00=2, 17:00=6, 18:00=2, 19:00=3, 20:00=3, 21:00=5, 22:00=3, 23:00=1
**Din:** Som=18, Mangal=18, Budh=10, Guru=13, Shukra=21, Ravi=1


_Raw detail: strategy.json_