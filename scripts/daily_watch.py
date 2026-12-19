# Investor Watch v1.17 — DAILY WATCH: "क्या नया" (roz ka saar)
# User (19 Dec 2026): "daily live update dekho, kab on ho raha hai, kab stop ho raha hai, kya entry rule hai".
# Har scan (scheduled ya manual) ya Reader EA ke data ke baad chalta hai. Koi password / MT5 nahi chahiye:
# sirf repo ki files padhta hai:  data/<acc>/history.json, live.json, strategy.json, scan.json
# Likhta hai:
#   data/<acc>/daily.json        — app + Claude routine ke liye "क्या नया" (has_new / problem)
#   data/<acc>/watch_state.json  — pichhli jaanch ka yaad (kaunse trade / magic / rule pehle dekhe)
#
# Usage: python scripts/daily_watch.py data/<acc> [--mode scan|ea] [--now <unix>]
# "Chalu / band" samay ANDAAZA hai: investor login se EA dikhta nahi, sirf uske trades + orders ki halchal.
import json, os, sys, time
from datetime import datetime, timedelta, timezone

VER = '1.17.1'
IST = timezone(timedelta(hours=5, minutes=30))
GAP_H = 3.0            # itne ghante koi halchal nahi = EA band (andaaza)
DAYS_KEEP = 14
LOG_KEEP = 60
NUM_TOL = 0.15         # strategy number 15% se kam badle to "badla" nahi (median hilta rehta hai)
MONTHS = ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर']
WATCH_KEYS = ('Timeframe', 'EntryRule', 'StartLot', 'LotMultiplier', 'LotAdd', 'GridGapPoints', 'MaxLevels',
              'BasketTargetUSD', 'TPPoints', 'SLPoints', 'TrailStartPoints', 'TrailDistancePoints',
              'PendingDistancePoints', 'PendingExpiryHours')
NAMES = {'Timeframe': 'Timeframe', 'EntryRule': 'Entry rule', 'StartLot': 'शुरू lot', 'LotMultiplier': 'Lot ×',
         'LotAdd': 'Lot +', 'GridGapPoints': 'Grid gap (points)', 'MaxLevels': 'Max levels',
         'BasketTargetUSD': 'Basket target $', 'TPPoints': 'TP (points)', 'SLPoints': 'SL (points)',
         'TrailStartPoints': 'Trailing शुरू', 'TrailDistancePoints': 'Trailing दूरी',
         'PendingDistancePoints': 'Pending दूरी (points)', 'PendingExpiryHours': 'Pending कितने घंटे'}


def load(path, default=None):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return default


def save(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def parse_t(s, off_h):
    """'2026.12.19 13:29:28' (server time) -> unix (UTC)."""
    if not s:
        return None
    try:
        d = datetime.strptime(str(s)[:19], '%Y.%m.%d %H:%M:%S')
    except ValueError:
        return None
    return (d.replace(tzinfo=timezone.utc) - timedelta(hours=off_h)).timestamp()


def ist(ts):
    return datetime.fromtimestamp(ts, IST)


def hm(ts):
    return ist(ts).strftime('%H:%M')


def day_hi(dkey):
    d = datetime.strptime(dkey, '%Y-%m-%d')
    return f'{d.day} {MONTHS[d.month - 1]}'


def when_hi(ts):
    d = ist(ts)
    h = d.hour % 12 or 12
    part = 'सुबह' if 4 <= d.hour < 12 else 'दोपहर' if d.hour < 16 else 'शाम' if d.hour < 20 else 'रात'
    return f'{d.day} {MONTHS[d.month - 1]}, {part} {h}:{d.minute:02d}'


def money(x):
    return ('+' if x >= 0 else '−') + '$' + f'{abs(x):.2f}'


def windows(times, gap_h=GAP_H):
    """halchal ke samay -> [(shuru, ant)] — beech me gap_h se lamba sannata = band."""
    out = []
    for t in sorted(times):
        if out and t - out[-1][1] <= gap_h * 3600:
            out[-1][1] = t
        else:
            out.append([t, t])
    return out


def events(hist, live, off_h):
    """sab halchal: deal (open/close), order lagna, order hatna. -> list of dict"""
    ev = []
    for d in hist.get('deals') or []:
        t = parse_t(d.get('time'), off_h)
        if t is None or not d.get('symbol'):
            continue
        ev.append({'t': t, 'k': 'open' if d.get('entry') == 'IN' else 'close' if d.get('entry') in ('OUT', 'OUT_BY', 'INOUT') else 'deal',
                   'ticket': d.get('ticket', 0), 'magic': d.get('magic', 0), 'sym': d.get('symbol', ''), 'cm': d.get('comment', '') or '',
                   'lot': d.get('volume', 0), 'pl': float(d.get('profit') or 0) if d.get('entry') != 'IN' else 0.0})
    for o in hist.get('orders') or []:
        if not o.get('symbol') or o.get('type') in ('BUY', 'SELL'):
            continue                              # market order = deal me pehle se
        t1, t2 = parse_t(o.get('setup'), off_h), parse_t(o.get('done'), off_h)
        base = {'ticket': o.get('ticket', 0), 'magic': o.get('magic', 0), 'sym': o.get('symbol', ''), 'cm': o.get('comment', '') or '',
                'lot': o.get('volume', 0), 'pl': 0.0}
        if t1:
            ev.append(dict(base, t=t1, k='place'))
        if t2 and o.get('state') in ('CANCELED', 'EXPIRED', 'REJECTED'):
            ev.append(dict(base, t=t2, k='cancel'))
    for o in (live or {}).get('orders') or []:
        t = parse_t(o.get('time'), off_h)
        if t:
            ev.append({'t': t, 'k': 'place', 'ticket': o.get('ticket', 0), 'magic': o.get('magic', 0), 'sym': o.get('symbol', ''),
                       'cm': o.get('comment', '') or '', 'lot': o.get('volume', 0), 'pl': 0.0})
    # ek hi order history + live dono me ho sakta hai
    seen, uniq = set(), []
    for e in sorted(ev, key=lambda x: x['t']):
        key = (e['k'], e['ticket'], int(e['t']))
        if key in seen:
            continue
        seen.add(key)
        uniq.append(e)
    return uniq


def day_rows(ev, now):
    by = {}
    for e in ev:
        by.setdefault(ist(e['t']).strftime('%Y-%m-%d'), []).append(e)
    rows = []
    for dk in sorted(by)[-DAYS_KEEP:][::-1]:
        L = by[dk]
        win = windows([e['t'] for e in L])
        rows.append({
            'date': dk,
            'opens': sum(e['k'] == 'open' for e in L),
            'closes': sum(e['k'] == 'close' for e in L),
            'pl': round(sum(e['pl'] for e in L if e['k'] == 'close'), 2),
            'placed': sum(e['k'] == 'place' for e in L),
            'cancelled': sum(e['k'] == 'cancel' for e in L),
            'first': hm(L[0]['t']), 'last': hm(L[-1]['t']),
            'on': [[hm(a), hm(b)] for a, b in win],
            'off': [[hm(win[i][1]), hm(win[i + 1][0])] for i in range(len(win) - 1)],
            'magics': sorted({e['magic'] for e in L}),
            'symbols': sorted({e['sym'] for e in L}),
            'lots': sorted({e['lot'] for e in L if e['k'] == 'open' and e['lot']}),
        })
    return rows


def ea_inputs(st):
    out = {}
    for ea in (st or {}).get('eas') or []:
        key = str(ea.get('magic', 0)) + ('m' if ea.get('manual') else '')
        inp = {k: v for k, v in (ea.get('inputs') or {}).items() if k in WATCH_KEYS}
        for row in ea.get('summary') or []:
            if row and row[0] == 'Trading time (IST)':
                inp['_time'] = str(row[1]).split(' (')[0]
        out[key] = {'inputs': inp, 'cm': (ea.get('comments') or [''])[0], 'trades': ea.get('trades', 0)}
    return out


def changed(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        if a == b:
            return False
        base = max(abs(a), abs(b), 1e-9)
        return abs(a - b) / base >= NUM_TOL
    return str(a) != str(b)


def status_now(ev, live, now, mode):
    pos = len((live or {}).get('positions') or [])
    pend = len((live or {}).get('orders') or [])
    last = ev[-1]['t'] if ev else None
    ago_h = (now - last) / 3600 if last else None
    if pos or pend:
        txt = '🟢 EA चालू लगता है — ' + ' और '.join(x for x in [f'{pos} trade खुले' if pos else '', f'{pend} pending order लगे' if pend else ''] if x)
        on = True
    elif last and ago_h <= GAP_H:
        txt = f'🟢 EA चालू लगता है — आख़िरी हलचल {hm(last)} बजे'
        on = True
    elif last:
        txt = f'⚪ EA रुका हुआ लगता है — आख़िरी हलचल {when_hi(last)} (कोई trade या order खुला नहीं)'
        on = False
    else:
        txt = '⚪ अभी तक कोई trade नहीं मिला'
        on = False
    return {'on': on, 'open': pos, 'pending': pend, 'last': when_hi(last) if last else '', 'txt': txt}


def problem_of(sc, live, now, mode, off_h, acc=''):
    if mode == 'ea':
        t = parse_t((live or {}).get('updatedAt'), off_h)
        if not t or now - t > 30 * 60:
            return 'ea_stale', 'VPS का Reader EA data नहीं भेज रहा (30 मिनट से ज़्यादा)। VPS पर MT5 चालू है और Reader EA chart पर लगा है, ये देखें।'
        return None, ''
    if not sc or sc.get('state') == 'done':
        return None, ''
    stage, msg = sc.get('stage') or '', sc.get('msg') or ''
    if stage == 'nosecret':
        return 'no_secret', f'रोज़ की जाँच के लिए password वाला GitHub secret नहीं मिला। INVESTOR-ID → Settings → Secrets and variables → Actions में secret WATCH_PASS_{acc} बनाकर उसमें investor password डालें।'
    if stage == 'login' or 'password' in msg.lower():
        return 'login_fail', f'Login नहीं हुआ — investor password शायद बदल गया है। नया password GitHub secret WATCH_PASS_{acc} में Update करें, अगली जाँच अपने-आप होगी।'
    return 'scan_error', 'आज की जाँच पूरी नहीं हुई (' + (msg[:120] or stage or 'setup') + ')। अगली बार फिर कोशिश होगी।'


def run(acc_dir, mode='scan', now=None):
    now = now or time.time()
    acc = os.path.basename(os.path.normpath(acc_dir))
    hist = load(os.path.join(acc_dir, 'history.json'), {}) or {}
    live = load(os.path.join(acc_dir, 'live.json'), {}) or {}
    st = load(os.path.join(acc_dir, 'strategy.json'), {}) or {}
    sc = load(os.path.join(acc_dir, 'scan.json'), None)
    old = load(os.path.join(acc_dir, 'watch_state.json'), None)
    prev = load(os.path.join(acc_dir, 'daily.json'), {}) or {}
    off_h = float(st.get('server_offset_h') or 0)

    ev = events(hist, live, off_h)
    rows = day_rows(ev, now)
    stat = status_now(ev, live, now, mode)
    pkey, ptxt = problem_of(sc, live, now, mode, off_h, acc)
    inputs = ea_inputs(st)
    if pkey and mode == 'scan':
        stat['txt'] += ' (पिछली सफल जाँच के हिसाब से)'

    deals_max = max([e['ticket'] for e in ev if e['k'] in ('open', 'close')] or [0])
    orders_max = max([e['ticket'] for e in ev if e['k'] == 'place'] or [0])
    magics = sorted({str(e['magic']) for e in ev})
    syms = sorted({e['sym'] for e in ev})
    cms = sorted({e['cm'] for e in ev if e['cm'] and e['k'] in ('open', 'place')})
    lots = {}
    hours = {}
    for e in ev:
        if e['k'] == 'open':
            lots.setdefault(str(e['magic']), set()).add(e['lot'])
            hours.setdefault(str(e['magic']), set()).add(ist(e['t']).hour)

    items, changes = [], []
    new = {'opens': 0, 'closes': 0, 'pl': 0.0, 'placed': 0}
    first = old is None
    fresh = pkey is None or pkey == 'ea_stale'   # data is baar naya padha gaya?
    if not first and pkey in (None, 'ea_stale'):
        nd = [e for e in ev if e['k'] in ('open', 'close') and e['ticket'] > old.get('deals_max', 0)]
        no = [e for e in ev if e['k'] == 'place' and e['ticket'] > old.get('orders_max', 0)]
        new = {'opens': sum(e['k'] == 'open' for e in nd), 'closes': sum(e['k'] == 'close' for e in nd),
               'pl': round(sum(e['pl'] for e in nd), 2), 'placed': len(no)}
        for m in magics:
            if m not in old.get('magics', []):
                cm = next((e['cm'] for e in ev if str(e['magic']) == m and e['cm']), '')
                changes.append(f'🆕 नया EA हिस्सा: magic {m}' + (f' ({cm})' if cm else ''))
        for s in syms:
            if s not in old.get('symbols', []):
                changes.append(f'🆕 नए symbol पर काम: {s}')
        for c in cms:
            if c not in old.get('comments', []) and not any(c in x for x in changes):
                changes.append(f'🆕 नया comment / strategy नाम: {c}')
        for m, ls in lots.items():
            was = set(old.get('lots', {}).get(m, []))
            if was:
                for l in sorted(ls - was):
                    changes.append(f'✏️ magic {m} ने नया lot लिया: {l}')
        for m, hs in hours.items():
            was = set(old.get('hours', {}).get(m, []))
            if len(was) >= 3:
                nh = sorted(hs - was)
                if nh:
                    changes.append(f'🕒 magic {m} ने नए समय पर entry ली: ' + ', '.join(f'{h}:00' for h in nh) + ' IST')
        for k, v in inputs.items():
            ov = (old.get('inputs') or {}).get(k)
            if not ov:
                continue
            for name, val in v['inputs'].items():
                if name in ov['inputs'] and changed(ov['inputs'][name], val):
                    label = 'चालू समय (IST)' if name == '_time' else NAMES.get(name, name)
                    changes.append(f'✏️ magic {k.rstrip("m")} — {label}: {ov["inputs"][name]} → {val} (अंदाज़ा)')
        if old.get('on') is not None and old.get('on') != stat['on']:
            changes.append('▶️ EA फिर चालू हुआ' if stat['on'] else '⏸️ EA रुक गया (कोई trade / order नहीं)')

    has_new = bool(new['opens'] or new['closes'] or new['placed'] or changes)
    prob_new = bool(pkey) and pkey != (prev.get('problem') or {}).get('key')

    # ---- Hindi lines (app + chat) ----
    if pkey:
        items.append('⚠️ ' + ptxt)
    items.append(stat['txt'])
    if first:
        items.append('📌 पहली रोज़ वाली जाँच — आज से जो नया होगा वो यहाँ दिखेगा।')
    elif fresh:
        if new['opens'] or new['closes'] or new['placed']:
            items.append(f'📈 पिछली जाँच के बाद: {new["opens"]} नए trade खुले, {new["closes"]} बंद ({money(new["pl"])}), {new["placed"]} pending order लगे')
        else:
            items.append('पिछली जाँच के बाद कोई नया trade या order नहीं।')
    items += changes
    if rows:
        r = rows[0]
        items.append(f'📅 {day_hi(r["date"])}: {r["opens"]} trade खुले, {r["closes"]} बंद ({money(r["pl"])}), '
                     f'{r["placed"]} order लगे · चालू (IST): ' + ', '.join(f'{a}–{b}' for a, b in r['on']))

    out = {
        'ver': VER, 'account': '***' + acc[-3:], 'mode': mode,
        'checked_at': int(now), 'checked': when_hi(now),
        'has_new': has_new and not first,
        'problem': {'key': pkey, 'txt': ptxt, 'new': prob_new} if pkey else None,
        'status': stat, 'new': new, 'changes': changes, 'items': items,
        'days': rows,
        'secret': 'WATCH_PASS_' + acc,
        'note': 'चालू / बंद समय अंदाज़ा है: investor login से EA नहीं दिखता, सिर्फ़ उसके trades और orders की हलचल। '
                + f'{int(GAP_H)} घंटे कोई हलचल नहीं = बंद माना।',
        'scan_run': (sc or {}).get('run', '') if mode == 'scan' else '',
    }
    logl = (prev.get('log') or [])
    logl = ([{'at': int(now), 'when': when_hi(now), 'new': new, 'changes': len(changes), 'problem': pkey or ''}] + logl)[:LOG_KEEP]
    out['log'] = logl
    save(os.path.join(acc_dir, 'daily.json'), out)

    if pkey in (None, 'ea_stale'):      # login fail par yaad mat badlo — agli safal jaanch pichhli se milaye
        save(os.path.join(acc_dir, 'watch_state.json'), {
            'at': int(now), 'deals_max': deals_max, 'orders_max': orders_max, 'magics': magics, 'symbols': syms,
            'comments': cms, 'lots': {k: sorted(v) for k, v in lots.items()}, 'hours': {k: sorted(v) for k, v in hours.items()},
            'inputs': inputs if inputs else (old or {}).get('inputs', {}), 'on': stat['on']})
    return out


def main():
    a = sys.argv[1:]
    if not a:
        print('usage: daily_watch.py data/<acc> [--mode scan|ea] [--now unix]')
        sys.exit(2)
    mode = a[a.index('--mode') + 1] if '--mode' in a else 'scan'
    now = float(a[a.index('--now') + 1]) if '--now' in a else None
    out = run(a[0], mode, now)
    print('\n'.join(out['items']))


if __name__ == '__main__':
    main()
