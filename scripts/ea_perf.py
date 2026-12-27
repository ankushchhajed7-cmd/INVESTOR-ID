# Investor Watch v1.19 — EA PERFORMANCE (ek EA ka hisaab, magic se)
# User (27 Dec 2026): "आप उसको पर्सनली मैनेज कर सकते हो क्या? जैसे वीपीएस पे लगाया तो वीपीएस पे से आप चेक कर सकते हो
#   किस तरह से चल रहा है।" + khata 434151546 (AMC BTC / AMCBTC v1.00 chal raha hai).
# watch.json me jis khate ke saath "perf": {...} ho, uske har scan ke baad:
#   history.json ke us EA ke deals (magic list + symbol) data/<login>/perf_deals.json me jodta hai (ticket se, kuch nahi mitata),
#   phir trades, win %, net, max drawdown, aaj ka P/L, khuli trade, chetavni -> data/<login>/perf.json + PERF.md
# Sab MT5 history (investor login) se. Ye EA ko kabhi nahi chhoota, koi order nahi.
import json, os, sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))


def load(p, d=None):
    try:
        with open(p, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return d


def save(p, obj, indent=None):
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, ensure_ascii=False, indent=indent, separators=None if indent else (',', ':'))
    os.replace(tmp, p)


def T(s):
    return datetime.strptime(str(s)[:19], '%Y.%m.%d %H:%M:%S')


def r2(x):
    return round(x + 0.0, 2)


def mine(d, cfg):
    try:
        m = int(d.get('magic') or 0)
    except Exception:
        return False
    if m not in cfg['magics']:
        return False
    pre = cfg.get('symbol_prefix') or ''
    return str(d.get('symbol', '')).upper().startswith(pre.upper())


def calc(deals, positions, cfg, off_h, prev):
    """deals = is EA ke saare deals (IN/OUT). positions = live.json ki khuli trades (is EA ki)."""
    since = cfg.get('since') or '2000-01-01'
    since_t = datetime.strptime(since, '%Y-%m-%d')
    by = defaultdict(list)
    for d in deals:
        by[d.get('position') or d['ticket']].append(d)
    trades = []
    for pos, L in by.items():
        L.sort(key=lambda x: (x['time'], x['ticket']))
        ins = [x for x in L if x.get('entry') == 'IN']
        outs = [x for x in L if x.get('entry') in ('OUT', 'OUT_BY', 'INOUT')]
        if not outs:
            continue
        t_open = T(ins[0]['time']) if ins else T(L[0]['time'])
        if t_open < since_t:
            continue
        net = sum(float(x.get('profit') or 0) for x in L)
        tf = cfg.get('tf_names', {}).get(str(L[0].get('magic')), str(L[0].get('magic')))
        trades.append({'pos': pos, 'open': ins[0]['time'] if ins else L[0]['time'], 'close': outs[-1]['time'],
                       'side': (ins[0]['type'] if ins else ('SELL' if outs[-1]['type'] == 'BUY' else 'BUY')),
                       'vol': float((ins[0] if ins else outs[-1]).get('volume') or 0),
                       'in': float(ins[0]['price']) if ins else None, 'out': float(outs[-1]['price']),
                       'net': r2(net), 'reason': outs[-1].get('reason', ''), 'tf': tf})
    trades.sort(key=lambda x: (x['close'], x['pos']))

    n = len(trades)
    wins = [t for t in trades if t['net'] > 0]
    loss = [t for t in trades if t['net'] < 0]
    net = sum(t['net'] for t in trades)
    gw, gl = sum(t['net'] for t in wins), -sum(t['net'] for t in loss)
    # band trades ki equity line par sabse badi girawat (peak -> neeche)
    run = peak = 0.0
    mdd = 0.0
    mdd_at = ''
    streak = worst_streak = 0
    for t in trades:
        run += t['net']
        peak = max(peak, run)
        if peak - run > mdd:
            mdd, mdd_at = peak - run, t['close']
        streak = streak + 1 if t['net'] < 0 else 0
        worst_streak = max(worst_streak, streak)
    cur_dd = peak - run
    floating = sum(float(p.get('profit') or 0) for p in positions)
    # khuli trade ke saath girawat (har scan par jo dikha) — pichhle scans ka sabse bura bhi yaad rakho
    eq_dd_now = max(0.0, peak - (run + floating))
    worst_eq_dd = max(float((prev or {}).get('worst_equity_dd') or 0), eq_dd_now, mdd)

    now_srv = datetime.now(timezone.utc) + timedelta(hours=off_h)
    today = now_srv.strftime('%Y.%m.%d')
    day = defaultdict(float)
    for t in trades:
        day[t['close'][:10]] += t['net']
    per_tf = defaultdict(lambda: {'n': 0, 'w': 0, 'net': 0.0})
    for t in trades:
        x = per_tf[t['tf']]
        x['n'] += 1
        x['w'] += t['net'] > 0
        x['net'] += t['net']
    reasons = defaultdict(int)
    for t in trades:
        reasons[t['reason'] or '?'] += 1

    warn = []
    lim_dd = float(cfg.get('max_dd_usd') or 0)
    lim_day = float(cfg.get('day_loss_usd') or 0)
    if lim_dd and worst_eq_dd >= lim_dd * 0.5:
        warn.append(f'Girawat ${worst_eq_dd:.2f} — EA ki ${lim_dd:.0f} wali seema ka {worst_eq_dd / lim_dd * 100:.0f}%')
    if lim_day and day.get(today, 0) <= -lim_day:
        warn.append(f'Aaj ka nuksaan ${-day[today]:.2f} — din ki ${lim_day:.0f} seema poori (EA aaj ruk jaana chahiye)')
    if worst_streak >= 5:
        warn.append(f'Lagatar {worst_streak} haar')
    if n >= 20 and len(wins) / n < 0.30:
        warn.append(f'Win sirf {len(wins) / n * 100:.0f}% ({n} trades)')
    nosl = [p for p in positions if not float(p.get('sl') or 0)]
    if nosl:
        warn.append(f'{len(nosl)} khuli trade bina SL ke (EA hamesha SL lagata hai — dekhna)')
    maxopen = int(cfg.get('max_open') or 0)
    if maxopen and len(positions) > maxopen:
        warn.append(f'{len(positions)} trade khuli, EA ki seema {maxopen}')
    big = float(cfg.get('big_loss_usd') or 0)
    bl = [t for t in trades if big and t['net'] <= -big]
    if bl:
        warn.append(f'{len(bl)} trade me ${big:.2f} se zyada nuksaan (sabse bura ${min(t["net"] for t in bl):.2f}) — fisalan/SL dekhna')

    return {
        'name': cfg.get('name', ''), 'since': since,
        'trades': n, 'wins': len(wins), 'losses': len(loss),
        'win_pct': r2(len(wins) / n * 100) if n else None,
        'net': r2(net), 'gross_win': r2(gw), 'gross_loss': r2(gl),
        'profit_factor': r2(gw / gl) if gl else None,
        'avg_win': r2(gw / len(wins)) if wins else None, 'avg_loss': r2(-gl / len(loss)) if loss else None,
        'best': r2(max((t['net'] for t in trades), default=0)), 'worst': r2(min((t['net'] for t in trades), default=0)),
        'max_dd_closed': r2(mdd), 'max_dd_at': mdd_at, 'dd_now_closed': r2(cur_dd),
        'open': len(positions), 'floating': r2(floating), 'equity_dd_now': r2(eq_dd_now), 'worst_equity_dd': r2(worst_eq_dd),
        'today': today, 'today_net': r2(day.get(today, 0)),
        'days': {k: r2(v) for k, v in sorted(day.items())[-14:]},
        'per_tf': {k: {'n': v['n'], 'win_pct': r2(v['w'] / v['n'] * 100), 'net': r2(v['net'])} for k, v in per_tf.items()},
        'reasons': dict(reasons), 'loss_streak_max': worst_streak,
        'last': trades[-10:], 'warnings': warn,
    }


def md(p, login, upd):
    L = [f"# {p['name'] or 'EA'} — hisaab (khata ***{login[-3:]})", '',
         f"Taaza: {upd} IST · shuru: {p['since']} · sirf is EA ke magic number ki trades (MT5 history se).", '']
    if not p['trades'] and not p['open']:
        L += ['Abhi tak koi trade band nahi hui.', '']
    else:
        L += ['| | |', '|---|---|',
              f"| Trades (band) | {p['trades']} |",
              f"| Jeet / Haar | {p['wins']} / {p['losses']} |",
              f"| Win % | {p['win_pct'] if p['win_pct'] is not None else '-'} |",
              f"| Net (band trades) | ${p['net']} |",
              f"| Profit factor | {p['profit_factor'] if p['profit_factor'] is not None else '-'} |",
              f"| Ausat jeet / haar | ${p['avg_win'] or 0} / ${p['avg_loss'] or 0} |",
              f"| Max drawdown (band trades) | ${p['max_dd_closed']} |",
              f"| Sabse buri girawat (khuli trade samet, scans me) | ${p['worst_equity_dd']} |",
              f"| Aaj ({p['today']}, server) | ${p['today_net']} |",
              f"| Khuli trade | {p['open']} (floating ${p['floating']}) |",
              f"| Lagatar haar (sabse zyada) | {p['loss_streak_max']} |", '']
        if p['per_tf']:
            L += ['**TF ke hisaab se:** ' + ' · '.join(f"{k}: {v['n']} trade, {v['win_pct']}%, ${v['net']}" for k, v in p['per_tf'].items()), '']
        if p['days']:
            L += ['**Din ke hisaab se (server date):** ' + ' · '.join(f"{k[5:]}: ${v}" for k, v in p['days'].items()), '']
        if p['last']:
            L += ['**Aakhri trades:**', '', '| band | TF | side | in → out | net | kaaran |', '|---|---|---|---|---|---|']
            for t in reversed(p['last']):
                L.append(f"| {t['close'][5:16]} | {t['tf']} | {t['side']} | {t['in']} → {t['out']} | ${t['net']} | {t['reason']} |")
            L.append('')
    L += ['**Chetavni:** ' + ('; '.join(p['warnings']) if p['warnings'] else 'koi nahi'), '']
    return '\n'.join(L)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        raise SystemExit('use: ea_perf.py data/<login>')
    d = args[0].rstrip('/\\')
    login = os.path.basename(d)
    if not login.isdigit():
        raise SystemExit('login galat')
    w = load('watch.json', {}) or {}
    cfg = next((a.get('perf') for a in w.get('accounts', []) if str(a.get('login')) == login and a.get('perf')), None)
    if not cfg:
        print('perf off for', login)
        return
    cfg = dict(cfg)
    cfg['magics'] = [int(x) for x in cfg.get('magics', [])]
    hist = load(os.path.join(d, 'history.json'), {}) or {}
    live = load(os.path.join(d, 'live.json'), {}) or {}
    strat = load(os.path.join(d, 'strategy.json'), {}) or {}
    off = float(strat.get('server_offset_h') or 0)
    sp = os.path.join(d, 'perf_deals.json')
    store = load(sp, {'deals': []}) or {'deals': []}
    by = {int(x['ticket']): x for x in store.get('deals', []) if 'ticket' in x}
    added = 0
    for x in hist.get('deals', []):
        if 'ticket' in x and mine(x, cfg) and int(x['ticket']) not in by:
            by[int(x['ticket'])] = x
            added += 1
    deals = sorted(by.values(), key=lambda x: (x['time'], x['ticket']))
    save(sp, {'deals': deals})
    positions = [p for p in live.get('positions', []) if mine(p, cfg)]
    prev = load(os.path.join(d, 'perf.json'), {}) or {}
    p = calc(deals, positions, cfg, off, prev)
    upd = datetime.now(IST).strftime('%d %b %Y, %I:%M %p')
    p['updated_ist'] = upd
    p['data_from'] = live.get('updatedAt', '')
    save(os.path.join(d, 'perf.json'), p, indent=1)
    with open(os.path.join(d, 'PERF.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(md(p, login, upd))
    print('perf', login, 'naye deals', added, 'trades', p['trades'], 'net', p['net'], 'dd', p['max_dd_closed'], 'warn', p['warnings'])


if __name__ == '__main__':
    main()
