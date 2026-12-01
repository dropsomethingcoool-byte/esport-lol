import json, socket
_o = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: [x for x in _o(*a, **k) if x[0] == socket.AF_INET]
import urllib.request
urllib.request.urlretrieve('https://esport-lol.com/live.json', '/tmp/lv.json')
d = json.load(open('/tmp/lv.json'))
ids = []
for st in d.get('stages', []):
    if st.get('slug') in ('swiss', 'play_ins'):
        for m in st.get('matches', []):
            if m.get('state') == 'completed':
                ids.append(m['id'])
json.dump(sorted(ids), open('data/consolidated_match_ids.json', 'w'), ensure_ascii=False, indent=2)
print('consolidated match_ids:', len(ids))
