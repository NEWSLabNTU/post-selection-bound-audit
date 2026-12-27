nvidia-smi -L >/dev/null
ps -o pid,ppid,user:16,lstart,etimes,args -p 2321296 | cut -c1-200
pp=$(ps -o ppid= -p 2321296); ps -o pid,user:16,lstart,args -p $pp | cut -c1-260
D=/tmp3/thsxw_wf/cl788/full02_20261130_r6
/usr/bin/python3 -I -B - <<'P'
import json,re
D='/tmp3/thsxw_wf/cl788/full02_20261130_r6'
for s in ('20261006','20261007','20261008'):
    p='%s/seed_%s/formal.gpu.json'%(D,s)
    try: t=open(p).read()
    except OSError as e: print(s,e.__class__.__name__); continue
    d=json.loads(t)
    if s=='20261006': print(t[:500])
    r=d if isinstance(d,list) else next((v for v in d.values() if isinstance(v,list)),[])
    keys=[k for k in (r[0] if r and isinstance(r[0],dict) else {})]
    print(s,len(r),keys)
    for k in keys:
        v=[x[k] for x in r if isinstance(x.get(k),(int,float))]
        if v: print('  ',k,min(v),max(v))
        elif 'mem' in k.lower(): print('  ',k,r[len(r)//2][k])
P