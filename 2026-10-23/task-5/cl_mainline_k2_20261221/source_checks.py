"""Independent checks of the menu-size comparison, using text and registered outputs only."""
from pathlib import Path
from datetime import datetime, timedelta
import csv, hashlib, json, re, zipfile
z=Path(__file__).resolve().parent
t=z.parent
lines=[]
def show(*v):lines.append(' '.join(map(str,v)))
def sha(f):return hashlib.sha256((t/f).read_bytes()).hexdigest()
def read(f):return (t/f).read_text(encoding='utf-8-sig')
def md(file,i):return [v.strip() for v in read(file).splitlines()[i-1].strip('|').split('|')]
a='cl155_seed2_posthoc_analyses/REPORT_CL155.md'
for i in (100,107,114):
 u,v,w=([float(j) for j in md(a,i+k)[-2:]] for k in (0,5,6))
 show('CL155',i,'H,W for 1,32,all',u,v,w,'change',*[round(x-y,4) for x,y in zip(w,u)])
cb='cl197_womd_probe_stage1/NUMERIC_TABLES_CL197.md'
for i in (36,43):
 for k in (1,2):
  rows=[md(cb,i+j)[k] for j in range(7)]
  assert all('2061' in r for r in rows)
  D,A,x,B,y,C,w=[float(r.split()[0]) for r in rows]
  assert max(abs(r) for r in [x-A+D,y-B+A,w-C+B])<1e-5
  show('CL197',('allow abstention' if i==36 else 'raw'),k+6,'D U1 U32 Uall',D,A,B,C,'differences',x,y,w,'Uall-D',round(C-D,5),'Uall/U1',round(C/A,4))
for panel in ['actual_J','P_diff']:
 data=list(csv.DictReader((z/'CELLS.tsv').open(encoding='utf-8'),delimiter='\t'))
 for q in '12345':
  f=[r for r in data if r['panel']==panel and r['quintile']==q and r['L']=='L>=53']
  assert len(f)==3
  for k in ['S','N','W','H','S_rate_part','S_y_part']:
   show(panel,q,'change '+k,*(round(float(r['high_low_'+k]),4) if r['high_low_'+k]!='NA' else 'NA' for r in f))
fr='cl436_womd_reader_implementation/s12/records'
fm=read(fr+'/cl436_formal_presign/FORMAL_CODE_MANIFEST.json')
for f in ['womdr/items18.py','womdr/seed_main.py','frozen/statistics_core.py']:
 p=fr+'/cl885_candidate_and_A/candidate/dev35/'+f
 assert sha(p) in fm
 show('AutoBot manifest',f,sha(p))
stats=sha(fr+'/cl885_candidate_and_A/candidate/dev35/frozen/statistics_core.py')
assert stats==sha('cl197_womd_probe_stage1/statistics_core.py')
wf=t/'cl1328_keyan10/wf'
with zipfile.ZipFile(wf/'cpu28/wf24/WF21_tree.zip') as zp:
 wfstats=zp.read('wf16/readers39/statistics_core.py')
 assert hashlib.sha256(wfstats.replace(b'from . import cl172_analysis as ADD',b'import cl172_analysis as ADD').replace(b'from . import cl155_posthoc as C155',b'import cl155_posthoc as C155')).hexdigest()==stats
 show('WF statistics_core differs by two relative imports',hashlib.sha256(wfstats).hexdigest())
 show('WF parent projection tags',zp.read('wf16/parent.py').decode().splitlines()[153].strip())
 for f in ['wf16/readers39/items18_k31.py']:
  show('WF reshape',zp.read(f).decode().splitlines()[79].strip())
for p in ('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json','cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt'):
 show('public projection',p,sha(p),'U32/Uall present?',bool(re.search('U32|Uall',read(p),re.I)))
d='cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/'
raw=read(d+'LAYOUT.tsv')
req=read('cl1330_keyan10/t1/REQUEST_r4.md')
assert sha(d+'LAYOUT.tsv') in req
for line in raw.splitlines():
 key,h,path=line.split('\t')
 if key.endswith(('reader_r2.py','main_candidate_CL1318.py','statistics_core.py','items18.py')):
  assert sha(d+path)==h
  show('DenseTNT binding',key,h)
  if key.endswith('statistics_core.py'):assert h==stats
for p in [d+'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py','cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py']:
 for i,row in enumerate(read(p).splitlines(),1):
  if any(k in row for k in ['.score_prepared(','.cl197_bootstrap(','summary=stats','folder/"seed.json"','receipts[seed]=private(']):show('static',Path(p).name,i,row.strip())
k='cl131_post_seed2_tools/phase_b/ssh_log/'
i0=datetime.fromisoformat('2026-12-20T10:23:07')
obs=[]
for event in (10293,10296):
 f=k+str(event)+'_10.4.42.241/'
 record=json.loads(read(f+'meta.json'))
 s=read(f+'stdout.txt')
 assert record['rc']==0 and record['stdout_sha256']==sha(f+'stdout.txt')
 obs.append((datetime.fromisoformat(s[:19]),int(re.search(r'GROUP_MARKERS (\d+)',s).group(1))))
 show('K6',event,*obs[-1])
last,n=obs[-1]
for stamp,i in ((i0,0),obs[0]):
 sec=(last-stamp).total_seconds()/(n-i)
 marker=last+timedelta(seconds=sec*(107-n))
 show('timing only from',i,'s/group',round(sec,3),'107',marker.isoformat(timespec='minutes'),'plus training only',*((marker+timedelta(hours=x)).isoformat(timespec='minutes') for x in (12,16)))
# No upper bound on unknown set-up times. Preserve prospective status.
text=('\n'.join(lines)+'\n').encode('utf-8')
dst=z/'SOURCES.txt'
if dst.exists():assert dst.read_bytes()==text
else:dst.write_bytes(text)
print(dst.name,sha(dst))
