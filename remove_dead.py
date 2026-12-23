import json

with open(r'C:\Users\Administrator\AppData\Roaming\winclaw\.openclaw\workspace\tvbox-config\config.json', 'r', encoding='utf-8') as f:
    config = json.load(f)

# 移除3个失效源
remove_keys = ['非凡资源', '极速资源', '暴风资源']
config['sites'] = [s for s in config['sites'] if s.get('key') not in remove_keys]

with open(r'C:\Users\Administrator\AppData\Roaming\winclaw\.openclaw\workspace\tvbox-config\config.json', 'w', encoding='utf-8') as f:
    json.dump(config, f, ensure_ascii=False, indent=2)

print("已移除非凡资源、极速资源、暴风资源")
print(f"剩余 type=1 源数量: {len([s for s in config['sites'] if s.get('type') == 1])}")
