from terminal24 import *
from difflib import unified_diff
from hashlib import sha256
root=P/'dense'
owner=h(P/'OWNER_E9_A02.txt');rq=h(P/'REQUEST_K6_CL1324.md');pr=h(log(9715))
assert owner=='d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d'
assert rq=='55ce6c39797f8aa1cc114ed57d27f3564d05fb5bc0fe3108f59df3af6e18c658'
assert h(num/'FILES.json')=='015fab4cb523f511109137cb02e68b8b61acb82eabb9dbf1df0da35f38e48ae0'
oracle=mt/'cl1324_mt/oracle_r3'
out=root/'numeric_a02';ora=root/'oracle_a02'
assert h(oracle/'FILES.json')=='a439cb4e0c0cd2c93d6e8976a7163dc5995c087eb2c70ca206e64255844891d2'
series=num/'k6r3/series19.py'
budget=num/'budget21_r2.py'
old={};raw={}
for origin in [num,oracle]:
 for n,g in json.loads(t(origin/'FILES.json')).items():
  path=origin/n
  old[path]=raw[path]=path.read_bytes()
  assert h(path)==g
def change(path,a,b):
 a=a.encode();b=b.encode()
 assert raw[path].count(a)==1,(path,a)
 raw[path]=raw[path].replace(a,b)
def dig(p):return sha256(raw[p]).hexdigest()
change(core,'RSS_LIMIT_GB = 12.0','RSS_LIMIT_GB = 32.0  # CL1324 E9 a02 only')
change(core,"    if g is not None and g > RSS_LIMIT_GB:","    if g is None: raise ResourceStop('resident memory unavailable')\n    if g > RSS_LIMIT_GB:")
man=next(num.rglob('dev35.tar.sha256'))
change(man,h(core)+'  cl298/cl298_core.py',dig(core)+'  cl298/cl298_core.py')
change(series,'from time import monotonic','from time import monotonic_ns')
change(series,'    start=monotonic()','    start=monotonic_ns()')
change(series,'        for index,key in enumerate(plan):','''        ready=monotonic_ns()
        runtime.cache_ready(ready-start)
        for index,key in enumerate(plan):''')
change(series,'                elapsed=monotonic()-start','''                end=monotonic_ns()
                elapsed=(end-start)/1e9''')
change(series,'runtime.confirm_signed_budget(pin,elapsed,PLAN)','runtime.confirm_signed_budget(pin,end-ready,PLAN)')
change(oracle/'coverage24.py',h(series),dig(series))
change(budget,h(series),dig(series))
change(budget,'import json, math, os, time','import json, math, os, time, resource')
change(budget,'t+106*1.25*t+7200','ceil(I+133.5G)+7200')
change(budget,'''def quote(t):
    need(type(t) in (float,int) and math.isfinite(t) and t>0)
    return math.ceil(t*267/2)+TAIL  # t + 106 * 1.25t + two hours''','''def quote(i,g):
    need(type(i) is type(g) is int and min(i,g)>0)
    return (2*i+267*g+1999999999)//2000000000+TAIL

def peak():
    k=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    need(k>0)
    return k''')
change(budget,'        self.i=0','        self.i=0\n        self.init_ns=None')
change(budget,'    def restricted_group_receipt(self,cfg,key,result):','''    def cache_ready(self,ns):
        self.checked()
        need(type(ns) is int and ns>0 and self.i==0 and self.init_ns is None)
        self.init_ns=ns
        self.original.cache_ready(ns/1e9,peak())
        need(self.check_room(self.cfg,self.pid,107) is True)

    def restricted_group_receipt(self,cfg,key,result):''')
change(budget,'    def confirm_signed_budget(self,cfg,elapsed,plan):','    def confirm_signed_budget(self,cfg,group_ns,plan):')
change(budget,'''        total=quote(elapsed)
        self.charged=elapsed*1.25''','''        total=quote(self.init_ns,group_ns)
        elapsed=(self.init_ns+group_ns)/1e9
        self.charged=group_ns*1.25/1e9''')
change(budget,'first_seconds=elapsed,estimate_seconds=total,','''first_seconds=elapsed,estimate_seconds=total,
                    init_seconds=self.init_ns/1e9,group_seconds=group_ns/1e9,peak_kib=peak(),''')
change(num/'runtime24.py','type(n) is int and 0<=n<=106','type(n) is int and 0<=n<=107')
au=num/'authority24.py'
for path in (au,num/'runtime24.py'):change(path,h(budget),dig(budget))
change(au,'t+106*1.25*t+7200','ceil(I+133.5G)+7200')
change(au,"    need(g['attempt'] and g['cpus']",f"""    need(g['attempt']=='DenseTNT-CL1324-E9-a02')
    need(g['remedy']=='{owner}')
    need(g['remedy_request']=='{rq}')
    need(g['predecessor']=='{pr}')
    need(g['cpus']""")
change(au,'''        # Only charge back fully sealed resident tmpfs pages. No credit for Python heap or shared mappings.
        ram=free+(banks() if n and free>=8*GB else 0)''','''        # Entry checks require the full original allocation. After caching, subtract
        # already resident pages from remaining demand once. Sealed pread-only
        # shmem is disjoint from anonymous process pages. No file RSS credit.
        ram=free
        if n:
            now={k:int(v.split()[0])*1024 for k,v in (line.split(':',1) for line in
                 Path('/proc/self/status').read_text().splitlines()) if k in ('RssAnon','VmRSS')}
            anon=now['RssAnon']
            rss=now['VmRSS']
            if not (0<=anon<=rss<=32*GB and free>=8*GB):
                ram=0
            else:
                ram+=banks()+anon''')
diff=''
for src,where in [(num,out),(oracle,ora)]:
 files={}
 for path in raw:
  if src not in path.parents:continue
  rel=path.relative_to(src).as_posix()
  if old[path]!=raw[path]:
   diff+=''.join(unified_diff(old[path].decode().splitlines(True),raw[path].decode().splitlines(True),fromfile=src.name+'/'+rel,tofile=where.name+'/'+rel))
  files[rel]=dig(path)
  f=where/rel;f.parent.mkdir(parents=True,exist_ok=True)
  with f.open('xb') as z:z.write(raw[path])
  assert h(f)==files[rel]
 with (where/'FILES.json').open('xb') as z:z.write(json.dumps(files,sort_keys=True).encode())
 print(where.name,len(files),h(where/'FILES.json'))
with (root/'a02.diff').open('xb') as z:z.write(diff.encode())
print('delta',h(root/'a02.diff'))
