import json
import urllib.request
import urllib.error
import time
import os
import sys

# Force UTF-8 stdout/stderr
sys.stdout = open(sys.stdout.fileno(), mode='w', encoding='utf-8', buffering=1)
sys.stderr = open(sys.stderr.fileno(), mode='w', encoding='utf-8', buffering=1)

with open(r"C:\Users\Administrator\AppData\Roaming\winclaw\.openclaw\workspace\tvbox-config\config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

urls = []

if "spider" in config and config["spider"]:
    urls.append(("spider", "spider", config["spider"]))

if "wallpaper" in config and config["wallpaper"]:
    urls.append(("wallpaper", "wallpaper", config["wallpaper"]))

for i, site in enumerate(config.get("sites", [])):
    key = site.get("key", "site_" + str(i))
    name = site.get("name", key)
    ext = site.get("ext", "")
    if isinstance(ext, str) and ext and not ext.startswith("{"):
        urls.append(("site", name, ext))
    elif isinstance(ext, dict):
        for k, v in ext.items():
            if isinstance(v, str) and v and (v.startswith("http://") or v.startswith("https://")):
                urls.append(("site_ext", name + "/" + k, v))

results = []
for idx, (cat, label, url) in enumerate(urls, 1):
    safe_label = label.encode("utf-8", errors="ignore").decode("utf-8")
    try:
        req = urllib.request.Request(url, method="HEAD")
        req.add_header("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        start = time.time()
        import ssl
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        resp = urllib.request.urlopen(req, timeout=8, context=ctx)
        elapsed = round(time.time() - start, 2)
        status = resp.getcode()
        results.append({"url": url, "status": status, "elapsed": elapsed, "label": label, "category": cat, "result": "alive"})
        print(str(idx) + " OK " + safe_label + " -> " + str(status) + " (" + str(elapsed) + "s)")
    except urllib.error.HTTPError as e:
        elapsed = round(time.time() - start, 2)
        results.append({"url": url, "label": label, "category": cat, "result": "dead", "error": "HTTP " + str(e.code) + ": " + str(e.reason), "code": e.code})
        print(str(idx) + " FAIL " + safe_label + " -> HTTP " + str(e.code))
    except urllib.error.URLError as e:
        elapsed = round(time.time() - start, 2)
        reason_str = str(e.reason)[:100] if e.reason else str(e)[:100]
        results.append({"url": url, "label": label, "category": cat, "result": "dead", "error": reason_str})
        print(str(idx) + " FAIL " + safe_label + " -> " + reason_str)
    except Exception as e:
        elapsed = 0
        err_str = str(e)[:100]
        results.append({"url": url, "label": label, "category": cat, "result": "dead", "error": err_str})
        print(str(idx) + " FAIL " + safe_label + " -> " + err_str)

alive = [r for r in results if r["result"] == "alive"]
dead = [r for r in results if r["result"] == "dead"]
print("=== Summary ===")
print("Total: " + str(len(results)))
print("Alive: " + str(len(alive)))
print("Dead: " + str(len(dead)))
for r in dead:
    print("DEAD: " + r["url"] + " | " + r.get("error", "unknown"))

# Save results
with open(r"C:\Users\Administrator\AppData\Roaming\winclaw\.openclaw\workspace\tvbox-config\url_check_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print("Saved url_check_results.json")
