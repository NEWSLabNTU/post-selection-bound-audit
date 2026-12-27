"""python -B check22.py ; local receipts and implementation arithmetic only."""
import sys, csv, ast, json, re, hashlib, zipfile, math
from pathlib import Path
from datetime import datetime as DT, timedelta
P=Path(__file__).resolve().parent if __file__!='<stdin>' else Path.cwd()/'cl_mainline_review_1322_20261218'
T=P.parent
D=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath';Y=D/'cl1322_dense'
J=T/'cl1322_keyan10';K=T/'cl1321_keyan10';W=T/'cl1314_wfo'
def txt(p):return p.read_text(encoding='utf-8-sig')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(p,h):
    assert p.resolve().is_relative_to(T) and sha(p)==h,(p,h)
def table(p):return list(csv.DictReader(txt(p).splitlines(),delimiter='\t'))
print('python',sys.version.split()[0],'no random draws; no model/dataset')
rows=table(J/'INDEX_CL1322.tsv')
for r in rows:
    p=T/r['relative_to_T5']
    check(p,r['sha256'])
    assert p.stat().st_size==int(r['bytes'])
print('index',len(rows),'unique paths',len({r['relative_to_T5'] for r in rows}))
for name in ('SUMMARY_CL1322.md','HANDOFF_CL1322.md'):
    p=J/name;claims=[l.split(' | ') for l in txt(p).splitlines() if re.match(r'^C\d+ \| ',l)]
    for tag,mode,path,h in claims:check(T/path[3:],h)
    print(name,sha(p),len(claims))
for p in sorted(J.glob('*.zip')):
    with zipfile.ZipFile(p) as z:
        for k in z.namelist():
            assert (J/k).resolve().is_relative_to(J) and (J/k).read_bytes()==z.read(k)
        print(p.name,len(z.namelist()),sha(p))
rr=[r for f in (J/'records').glob('DRIVE_CL1322*.tsv') for r in table(f)]
assert len(rr)==7
for r in rr:
    p=J/r['filename'];check(p,r['local_sha256'])
    assert p.stat().st_size==int(r['bytes']) and r['local_sha256']==r['drive_sha256']
print('recorded cloud claims vs local files',len(rr),'no remote Drive download')
for sub in ('linked22','batch22_r2'):
    r=Y/sub/'package'
    m=json.loads(txt(r/'MANIFEST.B1'))
    for n,h in m.items():check(r/n,h)
    print(sub,len(m),sha(r/'MANIFEST.B1'))
ab=J/'b3/r2/AB.sha256'
for pair in txt(ab).splitlines():
    h,n=pair.split()
    locs=[ab.parent/'AB'/n,D/'cl1318_dense/AB'/n,J/'b3'/Path(n).name,J/Path(n).name]
    assert any(z.is_file() and sha(z)==h for z in locs),n
assert sha(ab) in txt(J/'b3/r3/AB_inputs22.py') and sha(J/'b3/r3/AB_inputs22.py') in txt(J/'b3/r3/site22.py')
print('local B3/R9 manifest and call pair',len(txt(ab).splitlines()))
for tsv in (K/'t1_revision/SOURCES.tsv',K/'candidate/wf/LAYOUT21.tsv'):
    for row in txt(tsv).splitlines():
        h,n,p=row.split('\t')
        check(T/p,h)
    print(tsv.name,'source bindings',len(txt(tsv).splitlines()))
for row in txt(K/'candidate/MANIFEST.sha256').splitlines():
    h,n=row.split();check(K/'candidate'/n,h)
print('CL1321 supplement manifest',len(txt(K/'candidate/MANIFEST.sha256').splitlines()))
print('Cold file readbacks',1466+30+39+3,'original allocations',1167413248+6278078464)
obs=txt(P/'OBS_118.txt').split('118 read-only ')[1:]
def parse(z):
    when=DT.fromisoformat(z.splitlines()[2])
    a=[tuple(map(int,row)) for row in re.findall(r'^20261007\.\d/windows w=(\d+) a=(\d+) disk0=0 disk1=(\d+) other=0',z,re.M)]
    assert len(a)==2
    free=[int(n) for n in re.findall(r'^ext4\s+(\d+)',z,re.M)]
    return when,a,free
start=DT.fromisoformat('2026-12-17T23:59:35.738136+08:00')
sample=[parse(s) for s in obs]
when,a,f=sample[-1];new=[sum(e) for e in zip(*a)]
print('snap',when,'new w,a,B',new,'combined provisional',3049+new[0],1778203+new[1],'remaining',2809-new[0],1521051-new[1])
for first,prev in [(start,[0,0]),(sample[0][0],[r[1] for r in sample[0][1]])]:
    rates=[(a[i][1]-prev[i])/(when-first).total_seconds() for i in range(2)]
    remaining=max((n-a[i][1])/rates[i] for i,n in enumerate([748811,772240]))
    print('07 two lanes since',first.time(),[round(r,3) for r in rates],'ETA before close',when+timedelta(seconds=remaining))
floor=17000000000; aux=512000000; whole=19296333824
left=8896417792-new[2]
free=[f[0],f[1]-left-aux]
print('07 estimated payload left',left,'D1 residual after 17GB and full .512 GB allowance',free[1]-floor,'08 conservative free',free)
def cases(f):
    cap=[(b-x-aux-5858*4095)//5845 for b,x in zip(f,(32000000000,floor))]
    single=f[1]>=floor+aux+whole
    split=not single and min(cap)>0 and sum(cap)>=3299254+65536
    z=[f[0]-30512000000,f[1]-15512000000]
    fallback=f[1]>=24124000000 and sum(max(0,t) for t in z)<whole
    print('screen only',f,'single',single,'split',split,'NAS eligibility',fallback,'local caps',cap)
    return single,split,fallback
cases(free)
print('08 thresholds /D1 only',floor+aux+whole,'/NAS D1',floor+1024000000+3000000000+3100000000,'/NAS',1052420000000+1000000000+13*3100000000)
assert not any(cases([31000000000,35500000000]))
assert cases([31000000000,30000000000])==(False,False,True)
assert not any(cases([31000000000,21000000000]))
print('08 net production seconds at pre-stop mean',3299254*10872/1690245)
for l in txt(P/'OBS_241_139.txt').splitlines():
    m=re.fullmatch(r'C_PROGRESS (\d+) 5858 (\d+) 3150786 new \d+ (.+)',l)
    if m and int(m[1])==4300:last=(int(m[2]),DT.fromisoformat(m[3]))
    if m and int(m[1])==4350:
        ts=DT.fromisoformat(m[3]);speed=(int(m[2])-last[0])/(ts-last[1]).total_seconds()
        print('241 4300-4350 rate',speed,'to estimated handoff +2h if sustained', (ts+timedelta(seconds=(3150786-int(m[2]))/speed,hours=2)).astimezone(when.tzinfo))
folders=[T/f'cl{i}_keyan10' for i in (1320,1321,1322)]+[T/f'cl{i}_wf_main' for i in (1318,1319,1320,1321)]+[T/f'cl{i}_hp_origin' for i in (1319,1320,1321)]+[D/'cl1319_dense/C',Y,T/'cl829_mtr_formal_training_entry/exec/cl1321_mt']
search=[p for root in folders for p in root.rglob('*.py') if not set(p.parts)&{'work','records','__pycache__','venv','.venv'}]
print('Targeted caller search',len(search),'non-work Python files. No inference about other trees, dynamic dispatch or deployment.')
for p in sorted(search):
    for n,l in enumerate(txt(p).splitlines(),1):
        if re.search(r'\b(tables21\.(wf|arm|t1|plan|mtr_f|q6)\(|gain20\.wf\(|sink\.side21|receive\.side21)',l):
            print(p.relative_to(T),n,l.strip()[:100])
print('Q6 patch explicitly separate:', 'tables21.q6(reg,split20)' in txt(K/'candidate/q6/Q6_21.diff'))
