import json, urllib.request, urllib.error, time

# 更多候选源，包括一些可能替换非凡、极速、暴风的
candidates = [
    # 替换非凡资源 (cjffzy) - 搜索常见替代
    ("非凡资源", "https://cjffzy.com/api.php/provide/vod/"),
    ("非凡资源2", "https://cjffzy1.com/api.php/provide/vod/"),
    ("非凡资源3", "https://cjffzy2.com/api.php/provide/vod/"),
    # 替换极速资源 (jszy)
    ("极速资源2", "https://jszy1.com/api.php/provide/vod/"),
    ("极速资源3", "https://jszy2.com/api.php/provide/vod/"),
    ("极速资源", "https://jszyapi.com/api.php/provide/vod/"),
    ("快播资源", "https://www.kbfps.com/api.php/provide/vod/"),
    ("快播资源2", "https://kbfps1.com/api.php/provide/vod/"),
    # 替换暴风资源 (bfzy)
    ("暴风资源", "https://bfzyapi.com/api.php/provide/vod/"),
    ("暴风资源2", "https://bfzy1.com/api.php/provide/vod/"),
    ("暴风资源3", "https://bfzy2.com/api.php/provide/vod/"),
    # 其他可能稳定的源
    ("飘花资源", "https://www.piaohua.com/api.php/provide/vod/"),
    ("影狗资源", "https://www.ygys.me/api.php/provide/vod/"),
    ("天翼资源", "https://www.911ya.com/api.php/provide/vod/"),
    ("宝片资源", "https://bpfan.com/api.php/provide/vod/"),
    ("快影资源", "https://www.kuaivodcdn.com/api.php/provide/vod/"),
    ("老六资源", "https://lao6.com/api.php/provide/vod/"),
    ("爱看资源", "https://www.ikandy.biz/api.php/provide/vod/"),
    ("迷图资源", "https://www.mntuzyw.com/api.php/provide/vod/"),
    ("速来资源", "https://www.sulaiacd.com/api.php/provide/vod/"),
    # 一些新站
    ("红苹果", "https://www.hongmingapp.com/api.php/provide/vod/"),
    ("好色资源", "https://www.hsexzy.com/api.php/provide/vod/"),
    ("皇冠资源", "https://hghhh.com/api.php/provide/vod/"),
    ("博天堂", "https://bttcj.com/api.php/provide/vod/"),
    ("色猫资源", "https://sczy1.com/api.php/provide/vod/"),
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
