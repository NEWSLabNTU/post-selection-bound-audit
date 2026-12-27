"""Administrative comparison only. No candidate invocation or server access."""
from pathlib import Path
import hashlib,json,ast
X=Path(__file__).resolve().parent
def digest(o):return hashlib.sha256(json.dumps(o,sort_keys=True,allow_nan=False,ensure_ascii=False).encode()).hexdigest()
def diff(a,b,key):
    if type(a)!=type(b):print('type',key)
    elif isinstance(a,dict):
        if a.keys()!=b.keys():print('keys',key)
        for k in a.keys()&b.keys():diff(a[k],b[k],key+'.'+k)
    elif isinstance(a,list):
        if len(a)!=len(b):print('length',key)
        for i,(u,v) in enumerate(zip(a,b)):diff(u,v,key+'.'+str(i))
    elif a!=b:
        print(key, 'integer difference' if type(a)==int and key.endswith('.when') else 'other difference', b-a if type(a)==int else None)
s=(X/'r3accept241.sh').read_text(encoding='utf-8')
line=next(l for l in s.splitlines() if l.startswith('host,op,kit,pins,payload,raw='))
x=json.loads(ast.literal_eval(line.split('=',1)[1])[-1])
print('script matches input',x==json.loads((X/'r3accept241.json').read_bytes()))
for p in (X.parent/'n0_entry/records/cl1324_r3close',X.parents[1]/'cl131_post_seed2_tools/phase_b/ssh_log/9689_10.4.42.241/stdout.txt'):
    o=json.loads(next(l[8:] for l in p.read_text(encoding='utf-8').splitlines() if l.startswith('ADMIN24 ')))
    k=o['role']
    print(k,'original',digest(o['receipt']), 'pin',o['pin']==x['pins'][k]==digest(o['receipt']),'submitted',digest(x['records'][k]))
    diff(o['receipt'],x['records'][k],k)
