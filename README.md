# INVESTOR-ID
Read-only MT5/MT4 account watcher (Investor Watch PWA) — v1.17.0

## 📅 Roz ki apne-aap jaanch (Daily Watch)
- `watch.json` me jo khate hain, unki jaanch GitHub din me 4 baar khud karta hai (8 AM, 2 PM, 8 PM, 2 AM IST).
- Har khate ke liye ek baar repo secret banao: **Settings → Secrets and variables → Actions → New repository secret**, Name `WATCH_PASS_<account number>`, value = investor password.
- Nateeja: `data/<account>/daily.json` — EA kab chalu / band (andaaza), naye trades, naya magic / symbol, lot / samay / entry rule badlav, login fail. SAMU FX PRIME ke 🕵 EA जाँच aur Investor Watch ke Scan tab me dikhta hai.
- Khata jodna / hatana: Actions → Daily Watch → Run workflow (add + server, ya remove), ya SAMU FX PRIME ka 📅 button.
- VPS par Reader EA us khate ka live data bhej raha ho to scan ki jagah wahi data use hota hai (MT5 login nahi).
