import json, os

b = os.path.expanduser('~/market-hotspot/data')
items = json.load(open(os.path.join(b, 'alerts_pending.json')))
rec = [a for a in items if str(a.get('time', '')) >= '2026-11-29 00:00']
print('recent count', len(rec))
for a in rec[-30:]:
    print(a.get('time'), a.get('level'), a.get('market'), a.get('title'))
