from pathlib import Path
import hashlib,shutil,os,re,json
q=Path(__file__).resolve().parent
t=q.parents[2]
def check(got,expected):
 print('observed',got,'expected',expected)
 if got!=expected:raise ValueError('binding')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for name,h in [('cl1166_status_all_hosts_after_net_drop_and_rearm/RULING_CL1166_r2_STATUS_1103_AND_REARM_241_133_243.md','bf367e14c5f1e20908ca400e472ed97cfa7ba80918e8d87674bd7dcff2e4ba45'),('cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling/APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.md','3b7d984094ee334ec8a113552349eb8fccfe305ba7b4665ee77f1465043368d2')]:
 p=t/name
 check(digest(p),h)
 receipt=p.with_name('CLAIMS_'+p.stem+'.txt').read_text('utf8').splitlines()
 check(receipt[1],'draft sha256 after fill: '+h);check(receipt[-1],'RESULT: PASS')
for line in p.read_text('utf8').splitlines():
 if not re.match(r'^C\d+ \| (sha|exec|line) \| ',line):continue
 n,k,f,*v=line.split(' | ')
 print(n,f)
 path=t/f[3:]
 if k=='line':check(v[1][10:-1] in path.read_text('utf8').splitlines()[int(v[0])-1],True)
 else:check(digest(path),v[0])
for name,h in [('refs41.json','5f6f20f21511a36312864bd66fe227e49e9cced4b1781807867d6f9b1bc14296'),('subset41.json','d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026'),('records/loaded51.tsv','47379b29071d709b82b7591b7c58b79dac1b62c2ed62d54978811017498e48bd')]:
 print(name);check(digest(q/name),h)
check(json.loads((q/'subset41.json').read_bytes())['indices'],list(range(31)))
for s in ('reserved60_subset.json','transfer41_approved60.sh','transfer41_identity60.sh','foreground66.txt'):
 print(s);check(os.path.lexists(q/'records'/s),False)
free=shutil.disk_usage(q).free
print('free bytes',free);check(free>=32*1024**3,True)
print('LOCAL READY')
