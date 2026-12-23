import json, urllib.request, urllib.error, time, sys

urls_to_check = [
    ("非凡资源", "https://cjffzy.com/api.php/provide/vod/"),
    ("极速资源", "https://jszyapi.com/api.php/provide/vod/"),
    ("暴风资源", "https://bfzy2.com/api.php/provide/vod/"),
]

results = []
for name, url in urls_to_check:
    start = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        resp = urllib.request.urlopen(req, timeout=8)
        data = resp.read().decode("utf-8", errors="replace")
        elapsed = time.time() - start
        code = None
        msg = ""
        try:
            parsed = json.loads(data)
            code = parsed.get("code")
            msg = parsed.get("msg", "")
        except:
            code = resp.getcode()
            msg = "OK"
        alive = (code == 1) or (isinstance(code, int) and 200 <= code < 300)
        results.append({
            "key": name,
            "name": name,
            "api": url,
            "status": resp.getcode(),
            "elapsed": round(elapsed, 2),
            "code": code,
            "msg": msg,
            "alive": alive
        })
        print(json.dumps({"key": name, "status": resp.getcode(), "elapsed": round(elapsed, 2), "code": code, "msg": msg, "alive": alive}, ensure_ascii=False))
    except urllib.error.HTTPError as e:
        elapsed = time.time() - start
        results.append({
            "key": name,
            "name": name,
            "api": url,
            "status": e.code,
            "elapsed": round(elapsed, 2),
            "code": None,
            "msg": str(e),
            "alive": False
        })
        print(json.dumps({"key": name, "status": e.code, "elapsed": round(elapsed, 2), "code": None, "msg": str(e), "alive": False}, ensure_ascii=False))
    except Exception as e:
        elapsed = time.time() - start
        results.append({
            "key": name,
            "name": name,
            "api": url,
            "status": 0,
            "elapsed": round(elapsed, 2),
            "code": None,
            "msg": str(e),
            "alive": False
        })
        print(json.dumps({"key": name, "status": 0, "elapsed": round(elapsed, 2), "code": None, "msg": str(e), "alive": False}, ensure_ascii=False))
