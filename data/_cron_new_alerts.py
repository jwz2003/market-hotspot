import json, os

base = os.path.expanduser('~/market-hotspot/data')
lp = os.path.join(base, 'last_pushed.txt')
last = open(lp).read().strip() if os.path.exists(lp) else ''
items = json.load(open(os.path.join(base, 'alerts_pending.json')))
new = [a for a in items if str(a.get('time', '')) > last]
new.sort(key=lambda x: {'🔴': 0, '🟡': 1}.get(x.get('level'), 2))
print('LAST:', last or '(first)')
print('COUNT:', len(new))
for a in new[:12]:
    print(json.dumps(a, ensure_ascii=False))
