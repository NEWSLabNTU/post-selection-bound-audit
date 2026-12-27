"""Summarize measured values from the PC route capture. No network or study file access."""
import csv,datetime as dt,hashlib,io,json
from pathlib import Path
Z=Path(__file__).resolve().parent
T=Z.parents[3]
P=Z.parent
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,why):
    if not ok:raise ValueError(why)
def get(path,h):
    data=path.read_bytes()
    need(sha(data)==h,path)
    return data
def put(name,b):
    with (Z/name).open('xb') as f:f.write(b)
    print(name,len(b),sha(b))
def tpe(ns):
    s,n=divmod(int(ns),10**9)
    return dt.datetime.fromtimestamp(s,dt.timezone(dt.timedelta(hours=8))).strftime('%Y-%m-%dT%H:%M:%S.')+('%09d'%n)+'+08:00'
def tsv(rows):
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(rows)
    return f.getvalue().encode()
raw=get(Z/'activation_241.txt','793b29fc8d154ac572758ca942e87b02b25b3a765b38a64d88d6934f4db8d29f')
stat=get(Z/'stat_241.txt','f2c9a12565245176366371d806845fab40b86adf34f8d2e2ad72920c93a25fe0')
cfg=json.loads(get(Z/'preflight_r2.json','8f4ab2afbc7c1f1fe1a0b33ffbbf24f8f56acf1f4b852161fc68672a62655f42'))
lines=[l.split('\t') for l in raw.decode().splitlines() if l.strip()]
need(lines[-1]==['[ssh_log] #9402 host=10.4.42.241 rc=0'] and lines[-2][1:]==['tmux_submitted','cl1273'],'route')
need(lines[0][1:]==['host','newslab-server-241']+cfg['python'][:2],'host')
need(not (Z/'activation_241.err').read_bytes() and not (Z/'stat_241.err').read_bytes(),'stderr')
s=stat.decode().splitlines()[0].split()
need(s[0]=='stat' and len(s)==6 and '[ssh_log] #9401 host=10.4.42.241 rc=0' in stat.decode(),'stat')
statobj=dict(route=9401,receipt_sha256=sha(stat),at=tpe(s[1]),path=s[2],bytes=int(s[3]),mtime_ns=int(s[4]),mtime_taipei=tpe(s[4]),inode=int(s[5]),content_read=False)
roles=[]
runtime=P/'cl1258_runtime/SECTION3_RUNTIME.tsv'
code=T/'cl1271_wayformer_b_issuance/CODE43_CL1271.tsv'
for i,r in enumerate(csv.DictReader(io.StringIO(get(runtime,'c0577a15d66e4d017a1c0a554c721c1190e5de0c4e2e971c3aaafbb950a6ad4b').decode('utf-8-sig')),delimiter='\t'),2):
    roles.append(({'interpreter':'python','metadata':'METADATA','RECORD':'RECORD'}[r['role']],r['resolved'],r['planned_sha'],runtime,i))
for i,(n,h) in enumerate(cfg['code'],2):roles.append(('code','/home/thsxw/cl788/wf1206/code/'+n,h,code,i))
for i,(seed,k,p,h) in enumerate(cfg['inputs'],2):roles.append((str(seed)+':'+k,p,h,Z/'INPUTS_39.tsv',i))
for name,h in cfg['files']:roles.append(('stage','/home/thsxw/cl788/cl1273_standin/'+name,h,Z/('series_r2.py' if name=='series.py' else name),1))
rows=[]
for num,row in enumerate(lines[1:-2],2):
    if row[1]=='manifest':
        need(row[2:]==[cfg['manifest'],'43','166'],'manifest')
        continue
    ns,k,p,h,got=row
    role,dest,pin,source,src_line=roles[len(rows)]
    need((k,p,h)==(role,dest,pin) and got==h,num)
    rows.append(dict(CL='CL1273',host=lines[0][2],at=tpe(ns),role=k,source=str(source),source_line=src_line,target=p,planned_sha256=h,existing_sha256=got if k!='stage' else 'ABSENT_EXCLUSIVE_ROOT',placed_sha256=got if k=='stage' else '',result='MATCH',route=9402,line=num,receipt=str(Z/'activation_241.txt'),receipt_sha256=sha(raw)))
need(len(roles)==len(rows)==420,'coverage')
inp=[r for r in rows if r['role'].startswith('202610')]
need(len(inp)==39,'input roles')
a,b=tsv(rows),tsv(inp)
meta=dict(operator='Wayformer nuPlan executor',host=lines[0][2],route=9402,at=tpe(lines[0][0]),tmux_submitted=tpe(lines[-2][0]),receipt_sha256=sha(raw),stat=statobj,manifest=cfg['manifest'],runtime=333,code=43,roles=39,staged=5,total=len(rows),matched=len(rows),missing=0,conflicts=0,unchecked=0,all_rows_sha256=sha(a),input_rows_sha256=sha(b),standin_submitted=True,production_authorized=False)
put('EVIDENCE_241.tsv',a)
put('INPUTS_39_LIVE.tsv',b)
put('PREFLIGHT_241.json',(json.dumps(meta,indent=2)+'\n').encode())
print(meta)
