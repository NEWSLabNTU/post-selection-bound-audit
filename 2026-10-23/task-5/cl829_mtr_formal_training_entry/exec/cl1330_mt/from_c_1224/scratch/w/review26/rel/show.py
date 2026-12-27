import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
for k,v in d.items():
    if k in('code','conditions','order_control'): continue
    print(k, json.dumps(v,ensure_ascii=False)[:1800])
