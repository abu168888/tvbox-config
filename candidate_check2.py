import json, urllib.request, urllib.error, time

candidates = [
    ("量子资源", "https://cj.lzzyapi.com/api.php/provide/vod/"),
    ("速探资源", "https://szyyxs.cn/api.php/provide/vod/"),
    ("快看资源", "https://kuaikan-api.com/api.php/provide/vod/"),
    ("天空资源", "https://m2.zhuichenguangying.com/api.php/provide/vod/"),
    ("魔都TV", "https://modu.ink/api.php/provide/vod/"),
    ("爱酷资源", "https://api.izhk.cn/api.php/provide/vod/"),
    ("虎牙资源", "https://www.huyaapi.com/api.php/provide/vod/"),
    ("华为吧", "https://hw8.live/api.php/provide/vod/"),
    ("红牛影视", "https://www.hongniuzy6.com/api.php/provide/vod/"),
    ("奇优资源", "http://www.szrjt.com/api.php/provide/vod/"),
]

for name, url in candidates:
    start = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        resp = urllib.request.urlopen(req, timeout=5)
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
        alive = (code == 1)
        print(json.dumps({"key": name, "status": resp.getcode(), "elapsed": round(elapsed, 2), "code": code, "msg": msg, "alive": alive}, ensure_ascii=False))
    except Exception as e:
        elapsed = time.time() - start
        print(json.dumps({"key": name, "status": 0, "elapsed": round(elapsed, 2), "code": None, "msg": str(e), "alive": False}, ensure_ascii=False))
