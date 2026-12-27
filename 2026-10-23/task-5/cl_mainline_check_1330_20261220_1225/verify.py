"""Run with python -IB from T5. No imports from execution packages or access to research data."""
from pathlib import Path
from datetime import datetime,timedelta
import re,hashlib,json
p=Path
s=p(__file__).resolve().parent
mt=p('cl829_mtr_formal_training_entry/exec/cl1330_mt')
o=p('cl1330_hp_origin')
c=p('cl1330_keyan10')
d=p('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense')
logs=p('cl131_post_seed2_tools/phase_b/ssh_log')
def read(f):return f.read_text(encoding='utf-8-sig')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
for f,auth in [(c/'mt/ADDENDUM07.txt',c/'mt/OWNER07B.txt'),(c/'q6/REQUEST.txt',c/'q6/OWNER.txt'),(c/'q6/receiver30_r2.py',c/'q6/REQUEST.txt'),(o/'ac2.tsv',c/'q6/REQUEST.txt')]:
    assert sha(f) in read(auth)
    print('pin OK',f,sha(f))
def check(f,root):
    if f.suffix=='.tsv':
        rows=[x.split('\t') for x in read(f).splitlines() if x]
        entries={name:h for h,name in rows}
        assert len(entries)==len(rows)
    else: entries=json.loads(read(f))
    subset=[n for n in entries if p(n).suffix in {'.py','.c','.sh','.tsv','.so'}]
    for n in subset:
        path=root/n
        assert root.resolve() in path.resolve().parents and sha(path)==entries[n],n
    print(f,'source+layout verified',len(subset),'of',len(entries),'skipped',sorted(set(entries)-set(subset)))
    return entries
for t in [mt/'final07b/exception30',mt/'review7/code']:check(t/'FILES.tsv',t)
check(o/'ac2.tsv',o/'ac2')
ta=check(d/'FILES.json',d/'tree')
j=d/'join30'
tb=check(j/'FILES.json',j/'tree')
check(j/'outer30_r2.json',j/'outer30_r2')
assert {n for n in set(ta)|set(tb) if ta.get(n)!=tb.get(n)}=={'registrar24.py'}
assert (d/'tree/registrar24.py').read_bytes().replace(b'=cfg,main,ident(cfg),main',b'=cfg,ident(cfg),main')==(j/'tree/registrar24.py').read_bytes()
for f in ('FILES.json','outer30_r2.json'):
    assert sha(j/f) in read(c/'t1/verify_join.py')
    print('joined',f,sha(j/f),'in first draft?',sha(j/f) in read(c/'t1/REQUEST.txt'))
for h in ['139','241']:
    a,b=[int(re.search(r'^rchar: (\d+)',read(s/('PROGRESS'+h+i+'.txt')),re.M)[1]) for i in ('','B')]
    print(h,'rchar delta bytes over 53s',b-a)
marks=[datetime.fromisoformat(t[:26].replace('+','T')) for t in read(s/'SNAP241.txt').splitlines() if re.match(r'^2026-12-20\+\d\d:',t)]
assert len(marks)==6
avg=(marks[-1]-marks[0])/(len(marks)-1)
print('observed completion gaps_s',[(b-a).total_seconds() for a,b in zip(marks,marks[1:])],'mean_s',avg.total_seconds())
budget=read(logs/'10083_10.4.42.241/stdout.txt').splitlines()
decision=json.loads(budget[7].split(' ',4)[-1])
assert decision['choice']=='full107'
base=datetime.strptime('2026-'+budget[2].split('issued ')[1].strip(),'%Y-%m-%d %H:%M:%S')
for label,end in [('same pace',marks[-1]+avg*(107-len(marks))),('budget estimate',base+timedelta(seconds=decision['estimate_seconds']))]:
    print(label,'K6',end,'plus only T1 training proxy 12h / 16h',end+timedelta(hours=12),end+timedelta(hours=16))
print('Not a T1 wall-time estimate. Excludes actual admission, omitted computation, scoring, independent receipts and waiting.')
