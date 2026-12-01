import json, os, re, glob

ROOT = '/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir'

# 1. live.json keys + standings presence
lp = '/tmp/live.json'
if not os.path.exists(lp):
    import urllib.request, socket
    _o = socket.getaddrinfo
    socket.getaddrinfo = lambda *a, **k: [x for x in _o(*a, **k) if x[0] == socket.AF_INET]
    urllib.request.urlretrieve('https://esport-lol.com/live.json', lp)

d = json.load(open(lp, encoding='utf-8'))
print('=== live.json top-level keys ===')
print(list(d.keys()))
print('standings present:', 'standings' in d and bool(d.get('standings')))
print('next_match present:', 'next_match' in d)
print('results count:', len(d.get('results', [])))
print('upcoming count:', len(d.get('upcoming', [])))

for st in d.get('stages', []):
    ms = st.get('matches', [])
    done = [m for m in ms if m.get('state') == 'completed']
    print(f"stage {st.get('slug')}: {len(ms)} matchs ({len(done)} completed)")

# 2. DE result/standings pages
print('\n=== pages DE resultat/classement ===')
for fp in sorted(glob.glob(os.path.join(ROOT, 'content', '*.json'))):
    base = os.path.basename(fp)
    if base in ('ergebnisse.json', 'tabelle.json', 'spielplan.json'):
        dd = json.load(open(fp, encoding='utf-8'))
        wc = len(re.sub(r'<[^>]+>', ' ', dd.get('body', '')).split())
        print(f'  {base}: lang={dd.get("lang")} mots={wc} title={dd.get("title")}')

# 3. does live.json have standings data?
if d.get('standings'):
    print('\n=== standings[0] sample ===')
    print(json.dumps(d['standings'][0], ensure_ascii=False)[:800])
