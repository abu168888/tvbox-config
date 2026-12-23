import json, urllib.request, urllib.error, time

candidates = [
    # 已知常用稳定源
    ("宝片", "https://www.1080baopian.com/api.php/provide/vod/"),
    # 老站可能还在
    ("快播资源", "https://www.kbfps1.com/api.php/provide/vod/"),
    ("最大资源", "https://www.zuidaapi.com/api.php/provide/vod/"),
    ("影库资源", "https://www.ykdy8.com/api.php/provide/vod/"),
    ("乐播资源", "https://www.lbszy.com/api.php/provide/vod/"),
    ("金鹰资源", "https://jinyingzy.com/api.php/provide/vod/"),
    ("八戒资源", "http://cj.bajiezy9.com/api.php/provide/vod/"),
    ("金莲资源", "https://jnzycdn.com/api.php/provide/vod/"),
    ("快资源", "https://kuaiysii.com/api.php/provide/vod/"),
    # 影视聚合类
    ("诺讯资源", "https://www.nxflv.com/api.php/provide/vod/"),
    # 备用API
    ("ck资源备份", "https://www.ckzy2.com/api.php/provide/vod/"),
    ("影猫资源", "https://www.yingmcat.com/api.php/provide/vod/"),
    ("速雨资源", "https://subuyu.com/api.php/provide/vod/"),
    ("飞速资源", "https://www.feisuzy.com/api.php/provide/vod/"),
    ("天空资源", "https://www.mgtv123.com/api.php/provide/vod/"),
    ("樱花资源", "https://apiyh.com/api.php/provide/vod/"),
    ("乐活资源", "https://lhh22.com/api.php/provide/vod/"),
    ("百思派", "https://www.bsspy.com/api.php/provide/vod/"),
    ("360采集", "https://360zy.com/api.php/provide/vod"),
    ("极速资源", "https://jszy.tv/api.php/provide/vod/"),
]

for name, url in candidates:
    start = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"})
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
