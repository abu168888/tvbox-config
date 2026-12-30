import urllib.request
import json
import sys
import ssl
import socket

def check_source(api_url, name, timeout=8):
    """Check if a source is alive by making a simple HTTP request"""
    try:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        req = urllib.request.Request(api_url, method='HEAD')
        resp = urllib.request.urlopen(req, timeout=timeout, context=ctx)
        return {'name': name, 'api': api_url, 'alive': True, 'status': resp.status, 'error': ''}
    except urllib.error.HTTPError as e:
        # For some APIs, even 403/404 might mean the server is alive
        if e.code == 200:
            return {'name': name, 'api': api_url, 'alive': True, 'status': e.code, 'error': ''}
        return {'name': name, 'api': api_url, 'alive': False, 'status': e.code, 'error': str(e)}
    except Exception as e:
        return {'name': name, 'api': api_url, 'alive': False, 'status': 0, 'error': str(e)[:200]}

# Fetch remote config
url = 'https://raw.githubusercontent.com/abu168888/tvbox-config/main/config.json'
try:
    resp = urllib.request.urlopen(url, timeout=10)
    config = json.loads(resp.read().decode('utf-8'))
except Exception as e:
    print(f'ERROR: Failed to fetch remote config: {e}')
    sys.exit(1)

type1_sources = []
for site in config.get('sites', []):
    if site.get('type') == 1:
        type1_sources.append({
            'name': site.get('name', ''),
            'key': site.get('key', ''),
            'api': site.get('api', '')
        })

print(f'Total type=1 sources: {len(type1_sources)}')
print('---')
for s in type1_sources:
    print(f"{s['name']}|{s['key']}|{s['api']}")

# Check each source
print('=== CHECKING ===')
results = []
for s in type1_sources:
    r = check_source(s['api'], s['name'])
    results.append(r)
    status = 'ALIVE' if r['alive'] else 'DEAD'
    err_msg = r['error'][:50] if r['error'] else ''
    print(f"{status} | {r['name']} | {r['api']} | {err_msg}")

# Save results as JSON
alive = [r for r in results if r['alive']]
dead = [r for r in results if not r['alive']]
print(f'\n=== SUMMARY ===')
print(f'Alive: {len(alive)}, Dead: {len(dead)}')
print(json.dumps(results, ensure_ascii=False, indent=2))
