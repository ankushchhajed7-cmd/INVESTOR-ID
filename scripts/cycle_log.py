# Investor Watch v1.18 — HEDGE CHAKRA LOG (cycle log)
# User (23 Dec 2026): "आप इसको कंटिन्यू ऑनलाइन वॉच करेंगे तो थोड़ा सा ज़्यादा डिटेल में ध्यान में आएगा।"
# Har scan ke baad: history.json ke deals ko data/<login>/deals_all.json me jodta hai (ticket se, kuch nahi mitata),
# phir "martingale -> barabar lot ka ulta hedge -> hedge side ka grid -> sab saath band" wale chakra dhoondhta hai.
# Nateeja: data/<login>/cycles.json + CYCLES.md. Sab trades se ANDAAZA hai, EA ka code nahi.
# Sirf un khaton ke liye jinke watch.json me "cycles": true ho (ya --force).
import json, os, sys, statistics as st
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

def load(p, d=None):
    try:
        with open(p, encoding='utf-8') as f: return json.load(f)
    except Exception: return d

def save(p, obj, indent=None):
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, ensure_ascii=False, indent=indent, separators=None if indent else (',', ':'))
    os.replace(tmp, p)

def T(s): return datetime.strptime(s[:19], '%Y.%m.%d %H:%M:%S')

def r2(x): return round(x + 0.0, 2)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args: raise SystemExit('use: cycle_log.py data/<login> [--force]')
    d = args[0].rstrip('/\\'); login = os.path.basename(d)
    if not login.isdigit(): raise SystemExit('login galat')
    w = load('watch.json', {}) or {}
    on = any(str(a.get('login')) == login and a.get('cycles') for a in w.get('accounts', []))
    if not on and '--force' not in sys.argv:
        print('cycles off for', login); return
    hist = load(os.path.join(d, 'history.json'), {}) or {}
    strat = load(os.path.join(d, 'strategy.json'), {}) or {}
    off = float(strat.get('server_offset_h') or 0)
    allp = os.path.join(d, 'deals_all.json')
    store = load(allp, {'deals': []}) or {'deals': []}
    by = {int(x['ticket']): x for x in store.get('deals', []) if 'ticket' in x}
    keep = ('ticket', 'time', 'symbol', 'type', 'entry', 'volume', 'price', 'profit', 'magic', 'position', 'reason')
    added = 0
    for x in hist.get('deals', []):
        if x.get('type') not in ('BUY', 'SELL') or 'ticket' not in x: continue
        t = int(x['ticket'])
        if t not in by: added += 1
        by[t] = {k: x.get(k) for k in keep}
    deals = sorted(by.values(), key=lambda z: (z['time'], z['ticket']))
    save(allp, {'login_masked': '***' + login[-3:], 'updated': datetime.now(timezone.utc).strftime('%Y.%m.%d %H:%M:%S'), 'deals': deals})

    ist = lambda s: (T(s) - timedelta(hours=off) + timedelta(hours=5, minutes=30))
    prof = defaultdict(float); closed = {}; info = {}
    for x in deals:
        if x['entry'] == 'IN': info[x['position']] = x
        elif x['entry'] == 'OUT':
            prof[x['position']] += x['profit'] or 0; closed[x['position']] = x['time']

    # pass 1: kaun sa magic "hedge" hai (IN lot = dusre magic ke ulte khule lot ka jod)
    op = {}; match = Counter(); total = Counter()
    for x in deals:
        p = x['position']
        if x['entry'] == 'IN':
            opp = 'SELL' if x['type'] == 'BUY' else 'BUY'
            total[x['magic']] += 1
            if not any(o['magic'] == x['magic'] for o in op.values()):
                sums = defaultdict(float)
                for o in op.values():
                    if o['type'] == opp and o['magic'] != x['magic']: sums[o['magic']] += o['volume']
                if any(abs(v - x['volume']) < 0.0051 for v in sums.values()): match[x['magic']] += 1
            op[p] = x
        else: op.pop(p, None)
    hedge_m = {m for m in total if total[m] >= 5 and match[m] / total[m] >= 0.8}

    # pass 2: chakra
    op = {}; cycles = []; cur = None; mbaskets = []; mb = {}
    for x in deals:
        p = x['position']
        if x['entry'] == 'IN':
            m = x['magic']
            if m in hedge_m:
                opp = 'SELL' if x['type'] == 'BUY' else 'BUY'
                sums = defaultdict(list)
                for o in op.values():
                    if o['type'] == opp and o['magic'] not in hedge_m: sums[o['magic']].append(o)
                mm = min(sums, key=lambda k: abs(sum(o['volume'] for o in sums[k]) - x['volume'])) if sums else None
                mart = sorted(sums.get(mm, []), key=lambda o: o['time'])
                last = mart[-1] if mart else None
                gap = None
                if last: gap = (last['price'] - x['price']) if last['type'] == 'BUY' else (x['price'] - last['price'])
                fl = sum(((x['price'] - o['price']) if o['type'] == 'BUY' else (o['price'] - x['price'])) * o['volume'] * 100 for o in mart)
                cur = {'hedge': x, 'mart_magic': mm, 'mart': mart, 'members': [o['position'] for o in mart] + [p],
                       'gap': gap, 'mins': (T(x['time']) - T(last['time'])).total_seconds() / 60 if last else None,
                       'mart_float': fl, 'grid': [], 'maxlots': 0.0}
                cycles.append(cur)
                if mm in mb: mb[mm]['hedged'] = True
            elif cur and cur['hedge']['position'] not in closed or (cur and x['time'] <= closed.get(cur['hedge']['position'], '')):
                if m != cur['mart_magic']:
                    cur['grid'].append(x); cur['members'].append(p)
            if m not in hedge_m and (not cur or m == (cur or {}).get('mart_magic') or True):
                if not any(o['magic'] == m for o in op.values()):
                    mb[m] = {'magic': m, 'start': x['time'], 'pos': [], 'hedged': False}; mbaskets.append(mb[m])
                if m in mb: mb[m]['pos'].append(p)
            op[p] = x
            lots = sum(o['volume'] for o in op.values())
            if cur and p in cur['members']: cur['maxlots'] = max(cur['maxlots'], lots)
        else: op.pop(p, None)

    rows = []
    for c in cycles:
        h = c['hedge']; mem = c['members']
        done = all(q in closed for q in mem)
        g = c['grid']
        big = [o['volume'] for o in g if o['volume'] > 0.0101]
        row = {
            'hedge_ist': ist(h['time']).strftime('%d %b %H:%M'),
            'start_ist': ist(c['mart'][0]['time']).strftime('%d %b %H:%M') if c['mart'] else '',
            'mart_magic': c['mart_magic'], 'mart_side': c['mart'][0]['type'] if c['mart'] else '',
            'mart_trades': len(c['mart']), 'mart_lots': [r2(o['volume']) for o in c['mart']],
            'hedge_side': h['type'], 'hedge_lot': h['volume'], 'hedge_magic': h['magic'],
            'hedge_gap_usd': r2(c['gap']) if c['gap'] is not None else None,
            'hedge_after_min': r2(c['mins']) if c['mins'] is not None else None,
            'mart_float_at_hedge': r2(c['mart_float']),
            'grid_magic': g[0]['magic'] if g else None, 'grid_side': g[0]['type'] if g else None,
            'grid_start_sec': int((T(g[0]['time']) - T(h['time'])).total_seconds()) if g else None,
            'grid_trades': len(g), 'grid_big_lots': [r2(v) for v in big], 'max_open_lots': r2(c['maxlots']),
            'closed': done,
        }
        if done:
            end = max(closed[q] for q in mem)
            row.update({'end_ist': ist(end).strftime('%d %b %H:%M'), 'minutes': r2((T(end) - T(c['mart'][0]['time'] if c['mart'] else h['time'])).total_seconds() / 60),
                        'net_usd': r2(sum(prof[q] for q in mem))})
        rows.append(row)

    mstats = {}
    for m in sorted({c['mart_magic'] for c in cycles if c['mart_magic'] is not None}):
        bs = [b for b in mbaskets if b['magic'] == m and all(q in closed for q in b['pos'])]
        if not bs: continue
        nh = [b for b in bs if not b['hedged']]
        mstats[str(m)] = {'baskets': len(bs), 'hedged': len(bs) - len(nh),
                          'no_hedge_pl_median': r2(st.median([sum(prof[q] for q in b['pos']) for b in nh])) if nh else None}

    done = [r for r in rows if r['closed']]
    def med(v): return r2(st.median(v)) if v else None
    summ = {
        'deals_total': len(deals), 'deals_added_now': added,
        'from_ist': ist(deals[0]['time']).strftime('%d %b %Y %H:%M') if deals else '',
        'to_ist': ist(deals[-1]['time']).strftime('%d %b %Y %H:%M') if deals else '',
        'hedge_magics': sorted(hedge_m), 'cycles': len(rows), 'cycles_closed': len(done),
        'hedge_after_trades': dict(sorted(Counter(r['mart_trades'] for r in rows).items())),
        'hedge_gap_usd_median': med([r['hedge_gap_usd'] for r in rows if r['hedge_gap_usd'] is not None]),
        'hedge_after_min_median': med([r['hedge_after_min'] for r in rows if r['hedge_after_min'] is not None]),
        'hedge_lot_equal_pct': r2(100 * sum(1 for r in rows if abs(sum(r['mart_lots']) - r['hedge_lot']) < 0.0051) / len(rows)) if rows else None,
        'grid_same_side_pct': r2(100 * sum(1 for r in rows if r['grid_side'] == r['hedge_side']) / max(1, sum(1 for r in rows if r['grid_side']))),
        'grid_start_sec_median': med([r['grid_start_sec'] for r in rows if r['grid_start_sec'] is not None]),
        'cycle_net_median': med([r['net_usd'] for r in done]), 'cycle_net_sum': r2(sum(r['net_usd'] for r in done)),
        'cycles_negative': sum(1 for r in done if r['net_usd'] < 0),
        'cycle_minutes_median': med([r['minutes'] for r in done]),
        'max_open_lots': max([r['max_open_lots'] for r in rows] or [0]),
        'martingale_baskets': mstats,
    }
    save(os.path.join(d, 'cycles.json'), {'ver': '1.18.0', 'note': 'trades se andaaza, EA code nahi', 'summary': summ, 'cycles': rows}, indent=1)

    L = [f"# Hedge chakra log — ***{login[-3:]}", '',
         f"Data: {summ['from_ist']} → {summ['to_ist']} IST · {summ['deals_total']} deals (is baar naye {added})", '',
         '> Trades se nikala ANDAAZA. Chakra = martingale → barabar lot ka ulta hedge → hedge wali side ka grid → sab saath band.', '',
         '## Saar', '',
         f"- Chakra: {summ['cycles']} (band {summ['cycles_closed']}, ghaate me {summ['cycles_negative']})",
         f"- Hedge kitne martingale trades ke baad: {summ['hedge_after_trades']}",
         f"- Hedge lot = martingale ka kul lot: {summ['hedge_lot_equal_pct']}% · hedge aakhri trade se ${summ['hedge_gap_usd_median']} aage, {summ['hedge_after_min_median']} min baad (median)",
         f"- Grid hedge wali side: {summ['grid_same_side_pct']}% · hedge ke {summ['grid_start_sec_median']} sec baad shuru (median)",
         f"- Chakra nateeja: median ${summ['cycle_net_median']}, kul ${summ['cycle_net_sum']}, samay median {summ['cycle_minutes_median']} min",
         f"- Sabse zyada ek saath lot: {summ['max_open_lots']}",
         f"- Martingale baskets: {json.dumps(mstats, ensure_ascii=False)}", '',
         '## Aakhri 40 chakra (naya upar)', '',
         '| Hedge (IST) | Martingale | Hedge | Gap $ / min | Grid | Bade lot | Max lot | Band (IST) | Nateeja $ |',
         '|---|---|---|---|---|---|---|---|---|']
    for r in reversed(rows[-40:]):
        L.append(f"| {r['hedge_ist']} | {r['mart_side']} {'+'.join(str(v) for v in r['mart_lots'])} | {r['hedge_side']} {r['hedge_lot']} | "
                 f"{r['hedge_gap_usd']} / {r['hedge_after_min']} | {r['grid_side'] or '-'} ×{r['grid_trades']} | {', '.join(str(v) for v in r['grid_big_lots']) or '-'} | "
                 f"{r['max_open_lots']} | {r.get('end_ist', 'khula')} | {r.get('net_usd', '-')} |")
    with open(os.path.join(d, 'CYCLES.md'), 'w', encoding='utf-8', newline='\n') as f: f.write('\n'.join(L) + '\n')
    print('cycles', summ['cycles'], 'added deals', added)

if __name__ == '__main__':
    main()
