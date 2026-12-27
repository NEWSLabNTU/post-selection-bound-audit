"""PC evidence only. No imports of candidates, role code or model code."""
import ast,hashlib,json,re
from pathlib import Path
base=Path(__file__).resolve().parent
e=base.parent
q=e/'cl1312_139'
x=e/'cl1311_mtr139_r2'
m=e/'cl1311_mt241_local_r2'/'code'
b=e/'cl1309_mt_a02_bound'/'code'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(ok):
    if not ok:raise ValueError('PC evidence')
ast.parse((base/'acceptance.py').read_bytes())
print('parse only',sha(base/'acceptance.py'))
for f,sep in [(x/'CHAIN.sha256','  '),(x/'PACKAGE.sha256','  '),(m/'FILES.tsv','\t'),(b/'PACKAGE.tsv','\t')]:
    rows=[line.split(sep) for line in f.read_text().splitlines() if not line.startswith('sha256')]
    check(len({n for h,n in rows})==len(rows) and all(sha(f.parent/n)==h for h,n in rows))
    print(f.name,sha(f),len(rows),'matched')
for p in (x/'collect07c1312004.status',q/'c1312003_139.json',q/'c1312004_139.json',q/'site131401_139.json'):
    rec=json.loads(p.read_bytes())
    check(rec['rc']==0 and rec['stdout']==sha(p.with_suffix('.out')))
    print(p.name,rec['start'],rec['end'],rec['stdout'])
def take(text,pat):
    v=re.findall(pat,text,re.M)
    check(v and len(set(v))==1)
    return list(map(int,v[0]))
def counts(tag):
    return take((q/(tag+'_139.out')).read_text(),r'^C_COUNT \d+ (\d+) (\d+) JOURNAL_MTIME_NS (\d+) STABLE True$')
w0,a0,t0=counts('c1312003')
w,a,t=counts('c1312004')
obs=(q/'c1312004_139.out').read_text()
k,n,ns=take(obs,r'^C_RECENT_INTERVALS (\d+) ACTIONS_AFTER_BASE (\d+) ELAPSED_NS (\d+)$')
age=float(re.findall(r'^C_PID_ELAPSED_S ([0-9.]+)$',obs,re.M)[-1])
print('C',w,a,age,a/age,'delta',w-w0,a-a0,(t-t0)/1e9,(a-a0)*1e9/(t-t0),'recent',k,n,ns/1e9,n*1e9/ns)
disk=(q/'site131401_139.out').read_text()
nvme,home=[int(re.search('^SPACE '+p+r' \S+ ext4 \S+ (\d+) ',disk,re.M)[1]) for p in ['/var/tmp','/home/thsxw']]
arm=3150786*17113+5858*60
still=(3150786-a)*17113+(5858-w)*60
full08=2*arm+55000000000
print('NVMe',nvme,'short',arm+11000000000-nvme,'home',home,'08',full08,'07 remaining raw',still,
      'after remainder and full extras',home-full08-still-44000000000,'full 07 C+audit stress',home-full08-arm-44000000000)
