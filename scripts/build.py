#!/usr/bin/env python3
"""Every currency intervention by Japan since April 1991, from the Ministry of Finance.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, datetime, gzip, io, re, sys, time, urllib.request
from collections import defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://www.mof.go.jp/english/policy/international_policy/reference/feio/foreign_exchange_intervention_operations.csv'
RAW = ROOT / 'archive' / 'foreign_exchange_intervention_operations.csv.gz'
if '--offline' not in sys.argv:
    req = urllib.request.Request(URL, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: raw = urllib.request.urlopen(req, timeout=120).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(10 * (i + 1))
    RAW.write_bytes(gzip.compress(raw, 9, mtime=0))
rows = [(r + [''] * 9)[:9] for r in csv.reader(io.StringIO(gzip.decompress(RAW.read_bytes()).decode('cp932'), newline=''))]
rows = [[re.sub(r'\s+', ' ', c).strip() for c in r] for r in rows]
start = next(i for i, r in enumerate(rows) if r[3:6] == ['Year', 'Month', 'Day'])
assert any('100 million Yen' in ''.join(r) for r in rows[:start]), 'unit changed'
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
FULL = 'January February March April May June July August September October November December'.split()
CUR = {'US dollar': 'USD', 'Japanese yen': 'JPY', 'German mark': 'DEM', 'Indonesian rupiah': 'IDR', 'Euro': 'EUR'}
amount = lambda s: int(s.replace(',', ''))   # 100 million yen
ops, quarters, year, month, waiting = [], [], None, None, []
for r in rows[start + 1:]:
    q = re.fullmatch(r'(\w+) ?- ?(\w+) (\d{4})', r[3])
    if q:   # the line that closes a quarter
        a, b, y = FULL.index(q[1]), FULL.index(q[2]), int(q[3]); assert b == a + 2 and a % 3 == 0 and r[6], r
        total = amount(r[6]); assert abs(sum(o['x'] for o in waiting) - total) <= max(1, len(waiting) / 2), ('days do not add up to the quarter', r)
        assert all(o['date'][:4] == str(y) and a < int(o['date'][5:7]) <= b + 1 for o in waiting), ('day outside its quarter', r)
        quarters.append((y, a // 3 + 1, total, waiting)); waiting = []
    elif r[5]:   # a day
        if r[3]: year = int(r[3])
        if r[4]: month = MON.index(r[4][:3]) + 1
        m = re.fullmatch(r'the (.+?) ?\((bought|sold)\) ?the (.+?) ?\((bought|sold)\)', r[8]); assert m and m[2] != m[4] and r[6], ('unreadable line', r)
        bought, sold = (m[1], m[3]) if m[2] == 'bought' else (m[3], m[1])
        waiting.append(dict(date=datetime.date(year, month, int(r[5])).isoformat(), bought=CUR[bought], sold=CUR[sold], x=amount(r[6]))); ops.append(waiting[-1])
    elif r[6] or r[3].isdigit(): raise SystemExit(f'unreadable line: {r}')
assert not waiting and len(ops) >= 84 and len(quarters) >= 142 and quarters[0][:2] == (1991, 2), (len(ops), len(quarters), waiting)
assert all((b[0] * 4 + b[1]) - (a[0] * 4 + a[1]) == 1 for a, b in zip(quarters, quarters[1:])), 'a quarter is missing'
assert all(a['date'] <= b['date'] for a, b in zip(ops, ops[1:])) and all(0 < o['x'] < 300000 for o in ops), 'order or size'
bn = lambda x: f'{x / 10:.1f}'
side = lambda os, k: sum(o['x'] for o in os if o[k] == 'JPY')
end = lambda y, q: (datetime.date(y + q // 4, q % 4 * 3 + 1, 1) - datetime.timedelta(1)).isoformat()
O = [dict(date=o['date'], bought=o['bought'], sold=o['sold'], amount_jpy_bn=bn(o['x'])) for o in ops]
Q = [dict(quarter_end=end(y, q), yen_bought_jpy_bn=bn(side(w, 'bought')), yen_sold_jpy_bn=bn(side(w, 'sold')), total_jpy_bn=bn(t), days=len({o['date'] for o in w})) for y, q, t, w in quarters]
Y = defaultdict(list)
for y, q, t, w in quarters: Y[y] += w
A = [dict(year=y, yen_bought_jpy_bn=bn(side(w, 'bought')), yen_sold_jpy_bn=bn(side(w, 'sold')), days=len({o['date'] for o in w}), covers_to=max(end(a, b) for a, b, *_ in quarters if a == y)) for y, w in Y.items()]
def write(name, new, key, may_change=None):
    f = ROOT / 'data' / name
    if f.exists():   # published figures may not change, except the year still under way
        old = list(csv.DictReader(open(f))); now = {tuple(str(r[k]) for k in key): {k: str(v) for k, v in r.items()} for r in new}
        for i, r in enumerate(old): assert now.get(tuple(r[k] for k in key)) == r or (may_change and i == len(old) - 1), ('published row changed or gone', name, r)
    with open(f, 'w', newline='') as h:
        w = csv.DictWriter(h, list(new[0]), lineterminator='\n'); w.writeheader(); w.writerows(new)
write('interventions.csv', O, ('date', 'bought', 'sold')); write('quarterly.csv', Q, ('quarter_end',)); write('yearly.csv', A, ('year',), True)
print(len(O), 'operations,', len(Q), 'quarters to', Q[-1]['quarter_end'], A[-1])
