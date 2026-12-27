"""Only local administrative evidence, public code, plans and counts. Never execute candidate programs."""
from pathlib import Path
from datetime import datetime, timedelta, timezone
import csv, json, re, hashlib, zipfile, ast
from collections import Counter
t=Path("cl1318_keyan10")
b=Path(__file__).resolve().parent 
def sha(x):return hashlib.sha256(x).hexdigest()
def h(p):return sha(Path(p).read_bytes())
def tx(p):return Path(p).read_text(encoding="utf-8-sig")
def rows(p):return list(csv.DictReader(tx(p).splitlines(),delimiter="\t"))
def obj(p):return json.loads(tx(p))
def canon(q):return sha(json.dumps(q,sort_keys=True,separators=(',',':')).encode())
f=t/"SUMMARY_CL1318.md"
idx=t/"INDEX_CL1318.tsv"
z=t/"CL1318_20261217.zip"
for p in (f,t/"CLAIMS_SUMMARY_CL1318.txt",idx,t/"OWNER_CL1318.txt",z):print(p.name,h(p))
R=rows(idx)
assert len(R)==215
for r in R:
    p=Path(r["relative_to_T5"])
    assert not p.is_absolute() and ".." not in p.parts
    assert p.stat().st_size==int(r["bytes"]) and h(p)==r["sha256"],p
P={int(n):(Path(p),a) for n,p,a in re.findall(r"(?m)^C(\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})$",tx(f))}
assert len(P)==85 and all(h(p)==a for p,a in P.values())
def src(k):return P[k][0]
expected={Path(r['relative_to_T5']).relative_to(t).as_posix() for r in R if r['status']=='package'}|{idx.name}
with zipfile.ZipFile(z) as zz:
    assert sorted(zz.namelist())==sorted(expected) and all(zz.read(n)==(t/n).read_bytes() for n in expected)
D=rows(t/'records'/'DRIVE_CL1318.tsv')
assert len(D)==4 and all(h(t/r['filename'])==r['drive_sha256']==r['local_sha256'] and (t/r['filename']).stat().st_size==int(r['bytes']) for r in D)
print("OK: index",len(R),"claims",len(P),"ZIP members",len(expected),"local Drive receipt",len(D),"(no remote verification)")
A=[json.loads(l) for l in tx(src(45)).splitlines()]
assert ' '.join(j['event'] for j in A)=='spent start start public public close_digest closed close_digest closed exit exit PUBLIC_ONLY_MATCH'
assert A[0]['direct'] is False and A[0]['review']==h(src(40)) and A[0]['release']==h(src(41))
off=[j['offer'] for j in A[3:5]]
assert off[0]['keys']!=off[1]['keys'] and A[-1]['channel']==canon(off)
msg=b'DenseTNT CL1318 C public check only\n'
for i,(node,role) in enumerate((('newslab-118-server','B2-private-link'),('newslab-server-241','table-consumer'))):
    pub,closed,proof,end=A[3+i],A[6+2*i],A[5+2*i],A[9+i]
    u=pub['identity']
    assert u['host']==node==end['host']==proof['host']==A[i+1]['host'] and u['role']==role and u['pid']>0 and u['uid']==1000090 and u['user']=='thsxw' and u['direct'] is False
    assert off[i]['source'] is (i==0) and off[i]['spec']['profile']=='DenseTNT-C18-public-pc-memory' and off[i]['spec']['pair']==A[0]['pair']
    j=closed['receipt']
    assert j['channel']==canon(off) and j['identity']==u and j['size']==len(msg)==36
    assert j['payload']==sha(msg) and j['ack']==sha(b'ack '+sha(msg).encode()) and proof['actual']==proof['expected']==canon(j)
    assert j['ciphertext']==A[6]['receipt']['ciphertext'] and len(set(j['ciphertext']))==2
    assert j['authenticated_eof'] and j['stdin_eof'] and closed['stdout_eof'] and end['rc']==end['stderr_bytes']==0
assert json.loads(tx(src(44)).splitlines()[4])['exit_code']==0
print("C18 OK public only, 36 B, two identities, channel, both cipher digests, ACK, EOF, 3 exits 0. Duration s",(A[-1]['at_ns']-A[0]['at_ns'])/1e9)
groups=rows(src(64))
G={r['design_only']:r for r in groups}
assert len(groups)==len(G)==107
counts=Counter()
matches=Counter()
for j in groups:
    stream,k,axis,lev,br=[j[x] for x in ('stream','draw_label','axis','level','break')]
    assert j['background']==f'{stream}.{k}.P0.0.0' and j['background'] in G
    counts['independent' if stream=='accept' else 'shared_P0' if axis=='P0' else 'broken' if int(br) else 'dose']+=1
    if int(br):
        key=j['unbroken_comparator']
        other=f'{stream}.{k}.{axis}.{lev}.0'
        if key=='NA':assert other not in G
        else:assert key==other and key in G
        matches[(axis,lev,'residual_only' if key=='NA' else 'matched')]+=1
print('K6 planned groups',len(groups),dict(counts))
print('K6 planned breaks',sum(matches.values()),sorted(matches.items()),"matched",sum(v for k,v in matches.items() if k[-1]=='matched'))
print('107 equal serial runs, t=5 or 30 min, hours',107*5/60,107*30/60,'t for 24h in seconds',86400/107)
def layout(k):return [s.split('\t') for s in tx(src(k)).splitlines()]
old,new=layout(67),layout(68)
assert len(old)==len(new)==83
assert [i+1 for i,(a,c) in enumerate(zip(old,new)) if a!=c]==[81]
prep,pin=obj(src(72)),obj(src(66))
assert all(h(p)==v for v,n,p in new) and prep['layout']==h(src(68)) and pin['supervisor']==h(src(70))
assert h(src(73))==prep['bootstrap_external']==pin['bootstrap_separate'] and h(src(72))==pin['preparation']
assert not pin['release'] and not prep['issued'] and not prep['release'] and all(pin[k] is None for k in ('A','B','O_receipts'))
active=[n for v,n,p in new if prep['code'].get(n)==v]
assert len(active)==76 and len(prep['code'])==79
print('WF binding 83/83, only line 81 changed, runtime',len(active),'plus 3 admin digests and separate bootstrap. Not issued.')
dt=src(48).parents[2]
root=src(53).parent
pyfiles=sorted({*dt.rglob("*.py"),*root.rglob("*.py"),*src(52).parent.rglob("*.py")})
funcs={'route_once','verify_relay_release','verify_channel_attestation','verify_relay_eof'}
found=set()
refs=set()
for p in pyfiles:
    for n in ast.walk(ast.parse(tx(p))):
        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name in funcs:found.add(n.name)
        if isinstance(n,ast.ImportFrom) and 'k6_' in str(n.module):refs.add((p.name,n.module))
print('Static scope cl1318_dense, cl1318_keyan10/dense, cl1312_118/bridge:',len(pyfiles),'py, relay parent defs',sorted(found),'k6_ from-imports',sorted(refs))

obs=tx(b/'OBS_CL1318.txt')
segments=re.split(r'(?m)^## ',obs)[1:]
assert len(segments)==8 and all(l.splitlines()[0].endswith('rc 0') for l in segments)
tz=timezone(timedelta(hours=8))
def local(t):return datetime.fromtimestamp(t,tz).strftime('%m-%d %H:%M:%S')
def stamp(s):return datetime.fromisoformat(s).timestamp()
for q in (segments[0],segments[6],segments[7]):
    T=stamp(q.splitlines()[3])
    rows118=[tuple(map(int,j)) for j in re.findall(r'202610(0\d)\.([01])/windows w=(\d+) a=(\d+) disk0=(\d+) disk1=(\d+) other=(\d+)',q)]
    assert len(rows118)==4 and not any(j[-1] for j in rows118)
    left=[l for l in rows118 if l[0]==7]
    total=sum(l[3] for l in left)
    ll=[]
    for disk,dev,budget in ((4,'nvme0n1p2',57357765632),(5,'nvme1n1p1',46555235840)):
        sample=min(map(int,re.findall('/dev/'+dev+r'\s+(\d+) /',q)))
        billed=sum(j[disk] for j in rows118)
        room=sample+billed-budget
        ll.append((dev,sample,billed,room,room+512000000))
    print('118',local(T),'07 windows/actions',sum(l[2] for l in left),total,'device, min free, rounded written, batch, projected startup B',ll)
start=stamp(re.search(r'20261007.0/spawn:"at":"([^"]+)"',q)[1])
dt=T-start
dunits=[l[3] for l in left]
for mode,per,count in [('aggregate',total/dt,total),('slower-lane',2*min(dunits)/dt,2*min(dunits))]:
    finish=T+(3299254-count)/per+54.06
    close=finish+3299254/per+54.06
    print('118 estimate, incl 54.06 s readback per seed',mode,'equivalent a/s',round(per,3),'07',local(finish),'08',local(close),'B3 if immediate +14291s',local(close+14291))
q=segments[1]
marks={int(i)+1:(float(t0),int(j)) for i,t0,j in re.findall(r'mark \((\d+), ([\d.]+), \d+\) (\d+)',q)}
i=max(marks)
t0,c=marks[i]
base=2266659-marks[4120][1]
assert base==1662938
print('241 last commit',local(t0),i,base+c,'of 3150786; share',round((base+c)/3150786,5))
for k in (i-200,2980):
    rate=(c-marks[k][1])/(t0-marks[k][0])
    finish=t0+(3150786-base-c)/rate
    oo=finish+7200+0.182*3600
    print('241 since',k,'a/s',round(rate,4),'06',local(finish),'+2h',local(finish+7200),'O-net',local(oo),'HP-net 30.38,30.48,56.88 h',*[local(oo+v*3600) for v in (30.38,30.48,56.88)])
av=int(re.search(r'(?m)^Mem:.+?(\d+)$',q)[1])
a=prep['observation']
def hp(v):return v-a['hp']-a['wf']-a['combo_increment']-1
print('241 MemAvailable, other-cost ceiling (decimal bytes):',av,hp(av),'previous same formula',hp(121253761024),hp(a['available']))
q=segments[2]
wall=stamp(q.split()[2])
w,c,t1=map(int,re.search(r'Ctotal (\d+) (\d+) (\d+)',q).groups())
elapsed=int(re.search(r'(?m)^ *4126006 +2496744 +(\d+) ',q)[1])
tprev,prev_actions,_prev_mtime=map(int,re.search(r"\['C_COUNT', '(\d+)', '1323', '(\d+)', 'JOURNAL_MTIME_NS', '(\d+)'",tx(src(24))).groups())
print('139 07 C',w,c,'PC',local(wall),'remote',local(t1/1e9))
for span,rate in [('since-start',c/elapsed),('since-1323',(c-prev_actions)/((t1-tprev)/1e9))]:
    t7=wall+(3150786-c)/rate
    print('139',span,'a/s',round(rate,4),'07 net',local(t7),'08 incl 2+0.25+1.855+0.5+2 h',local(t7+3150786/rate+6.605*3600))
