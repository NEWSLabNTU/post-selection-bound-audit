"""PC administrative receipt reconciliation only."""
from pathlib import Path
import csv,hashlib,json,ast,sys,re
from datetime import datetime
d=Path(__file__).resolve().parent
g=d.parent
t=g.parent
r=g/'n0_entry/records'
v=g/'cl1308_dense_receive'
log=t/'cl131_post_seed2_tools/phase_b/ssh_log'
def read(p):return p.read_text(encoding='utf-8')
def check(p,h):
    observed=hashlib.sha256(p.read_bytes()).hexdigest()
    print(p.name,observed,'expected',h,'MATCH' if h==observed else 'HOLD')
    if h!=observed:raise ValueError(p)
def pins(p):
    for row in read(p).splitlines():
        _,_,path,h=row.split(' | ')
        file=t/path[3:]
        check(file,h)
        if file.suffix=='.py':ast.parse(file.read_bytes())
pins(d/'PC_ENTRY_PINS.txt')
pins(d/'sample_pins.txt')
check(v/'A01_BINDINGS.tsv','d20874c81fd1ce99670d501a0957cd70ed6d18d147a6446f59e36e0a2f7b5305')
rows=list(csv.DictReader(read(v/'A01_BINDINGS.tsv').splitlines(),delimiter='\t'))
for x in rows:check(t/x['path_from_T5'],x['sha256'])
print('A01 rows',len(rows))
for n,script in [(9640,d/'inspect241.sh'),(9641,g/'cl1312_AB/quota_AB.sh'),(9642,d/'area241.sh')]:
    p=log/f'{n}_10.4.42.241'
    m=json.loads(read(p/'meta.json'))
    print(n,m['start'],m['end'],m['rc'])
    assert m['rc']==0
    check(script,m['request_sha256'])
    for stream in ['stdout','stderr']:check(p/(stream+'.txt'),m[stream+'_sha256'])
for name,script in [('state',g/'cl1307_dense118/state118.sh'),('metadata',d/'inspect118.sh'),('area',d/'area118.sh'),('archive',d/'archive118.sh'),('quota',g/'cl1312_AB/quota_AB.sh')]:
    msg=read(r/('cl1313_'+name+'01'))
    assert msg.strip().endswith('EXIT 0')
    check(script,re.search(r'SCRIPT_SHA256 (\w+)',msg)[1])
    check(g/'n0_entry/tools/n0_118.py',re.search(r'TOOL_SHA256 (\w+)',msg)[1])
def volume(file):
    items=json.loads(next(line for line in read(file).splitlines() if line.startswith('[{')))
    for x in items:
        assert x['site_criterion'] and x['block']==4096
        print(x['path'],x['available'],x['free_inodes'],x['block'])
    return [x['available'] for x in items]
prev=volume(r/'cl1312_quota118_01')
free=volume(r/'cl1313_quota01')
volume(log/'9641_10.4.42.241/stdout.txt')
print('net change across original two snapshots', [x-y for x,y in zip(free,prev)])
N=3299254
W=5845
b2=896234890
a=2661359616
def project(f,k,future):
    avail=[f[i]-(30-15*i)*10**9-future*i-512000000-k*5858*4095 for i in range(2)]
    caps=[x//(k*W) for x in avail]
    lo,hi=max(0,N-caps[1]),min(N,caps[0])
    print('wave',k,'slack',sum(avail)-k*W*N,'root rows interval',lo,hi,'inodes above floor each',k*5858)
    if lo>hi:return
    x=min(hi,max(lo,(N+caps[0]-caps[1])//2))
    print('target',x,N-x,'prefix support',lo+7472<=x<=hi-7472)
    if k==2:
        landed=[f[i]-k*(W*cnt+5858*4095) for i,cnt in enumerate([x,N-x])]
        print('after pair scenario at target, maximum rounding, before incremental receipts',landed)
        project(landed,1,future)
for reclaim in (0,a):
    print('conditional only, new blocks',reclaim)
    f=[free[0],free[1]+reclaim]
    for spend in (0,b2):
        print('B2 consumed scenario',spend,'pending reserve',b2-spend)
        for k in (3,2):project([f[0],f[1]-spend],k,b2-spend)
    print('08 best case after B2 with zero spend, pair retained payload only',sum(f)-2*W*N-65356116650)
print('241 rounded payload only',3*((N*2933+4095)//4096)*4096)
out=read(log/'8358_10.4.42.241/stdout.txt')
src=read(r/'cl1192_ctrain_relay_01')
for msg,k in [(src,'RELAY'),(out,'LAND')]:
    sizes=[int(line.split()[3]) for line in msg.splitlines() if line.split()[1:2]==[k]]
    print(k,len(sizes),sum(sizes))
    assert len(sizes)==18 and sum(sizes)==232229958
print('Elapsed including overhead:')
m=json.loads(read(log/'8358_10.4.42.241/meta.json'))
for start,end in [(src.split()[1],src.split()[-3]),(m['start'],m['end'])]:
    s=(datetime.fromisoformat(end)-datetime.fromisoformat(start)).total_seconds()
    print(start,end,s,232229958/s/1e6,'MB/s')
