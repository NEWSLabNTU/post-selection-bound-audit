import json
T='C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff9_t4/'
def lists(x, at=''):
    if isinstance(x, dict):
        for k, v in x.items(): yield from lists(v, at + '/' + k)
    elif isinstance(x, list):
        yield len(x), at
        for v in x: yield from lists(v, at + '[]')
for j in ('jointA', 'jointB'):
    for k in ('STATISTICS','PROJECTION','PROFILE','ENDPOINT'):
        d=json.load(open(T+'%s/aggregate/MTR_F_%s_PRIVATE.json'%(j,k),encoding='utf-8'))
        s={}
        for n,a in lists(d): s.setdefault(n,set()).add(a)
        print(j,k,{n:(len(v),sorted(v)[:2]) for n,v in s.items()})
h=json.loads(open(T+'s06/F_projection','rb').readline())['document']
print(list(h)); print(h['support']); print(json.dumps(h['point']['primary'])); print(json.dumps(h['point']['variants']['top1'])[:900]); print(json.dumps(h['companion']['top1']['delete'])[:1500])
h=json.loads(open(T+'s06_flat/F_projection','rb').readline())['document']
print(h['support'], h['suppressed']); print(json.dumps(h['point']['primary'])); print(json.dumps(h['companion']['top1']['delete'])[:900])
p=json.loads(open(T+'s06/F_product','rb').readline()); print(json.dumps(p['item_12a'])[:600]); print(p['executed'],p['native27'])
import os; print(os.listdir(T+'jointA/aggregate'), os.listdir(T+'s06'))
