import json
import urllib.request
import ssl
import time

with open(r'C:\Users\Administrator\AppData\Roaming\winclaw\.openclaw\workspace\tvbox-config\config.json', 'r', encoding='utf-8') as f:
    config = json.load(f)

sources = []
for site in config.get('sites', []):
    if site.get('type') == 1:
        sources.append({
            'key': site.get('key', ''),
            'name': site.get('name', ''),
            'api': site.get('api', '')
        })

ssl_ctx = ssl.create_default_context()
timeout = 8

results = []
for s in sources:
    url = s['api']
    start = time.time()
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})
        resp = urllib.request.urlopen(req, timeout=timeout, context=ssl_ctx)
        data = resp.read()
        elapsed = round(time.time() - start, 2)
        try:
            jdata = json.loads(data)
            code = jdata.get('code', 0)
            msg = jdata.get('msg', '')
        except:
            code = 0
            msg = 'parse_error'
        results.append({'key': s['key'], 'name': s['name'], 'api': url, 'status': resp.status, 'elapsed': elapsed, 'code': code, 'msg': str(msg)[:200], 'alive': True})
    except Exception as e:
        elapsed = round(time.time() - start, 2)
        results.append({'key': s['key'], 'name': s['name'], 'api': url, 'status': 0, 'elapsed': elapsed, 'code': -1, 'msg': str(e)[:300], 'alive': False})

with open(r'C:\Users\Administrator\AppData\Roaming\winclaw\.openclaw\workspace\tvbox-config\health_check_results.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(json.dumps(results, ensure_ascii=False, indent=2))
