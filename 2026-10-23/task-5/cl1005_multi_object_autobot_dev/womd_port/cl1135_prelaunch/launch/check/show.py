import json
m=json.load(open('fetched/root/RESULTS_MAIN.json',encoding='utf-8'))
for k,v in m.items():
    if k not in('additive_approximation',): print('##',k, json.dumps(v,ensure_ascii=False,indent=None)[:3500])
r=json.load(open('fetched/reg/READINGS.json',encoding='utf-8'))
def walk(x,p,d):
    if isinstance(x,dict) and d:
        for k,v in x.items(): walk(v,p+'/'+k,d-1)
    else: print(p, json.dumps(x)[:200])
print('=====REG'); walk(r,'',4)
