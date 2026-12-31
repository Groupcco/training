"""Copy Aspire staff login pages (encrypted, saved by the tracker in staff/<id>/hubLogin/main) into aspire/k/<hash>.txt.
Usage: python3 -I tools/hub_sync.py [--prune] <saved db_get file> ...   (run from the repo root)
--prune removes login files for anyone not in the given files (staff who left).
Only writes files whose name is a 64-char hex hash and whose content is base64url text."""
import sys, json, re, os
out = 'aspire/k'; os.makedirs(out, exist_ok=True); n = 0; keep = set()
prune = '--prune' in sys.argv
for p in [a for a in sys.argv[1:] if a != '--prune']:
    for line in open(p, encoding='utf-8'):
        i = line.find('{')
        if i < 0: continue
        try: d = json.loads(line[i:])
        except Exception: continue
        d = d.get('data', d)
        h, b = str(d.get('h', '')), str(d.get('b', ''))
        if re.fullmatch(r'[0-9a-f]{64}', h) and re.fullmatch(r'[A-Za-z0-9_-]{40,}', b):
            keep.add(h + '.txt'); fn = os.path.join(out, h + '.txt')
            if not os.path.exists(fn) or open(fn).read().strip() != b:
                open(fn, 'w').write(b + '\n'); n += 1
removed = 0
if prune and keep:
    for f in os.listdir(out):
        if re.fullmatch(r'[0-9a-f]{64}\.txt', f) and f not in keep: os.remove(os.path.join(out, f)); removed += 1
print('updated', n, 'removed', removed)
