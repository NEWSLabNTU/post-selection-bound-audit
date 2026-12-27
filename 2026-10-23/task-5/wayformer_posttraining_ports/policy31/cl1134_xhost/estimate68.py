"""Read only formal timing, hardware and cache header counts. No server."""
import csv,hashlib,json,re,os
from pathlib import Path
q=Path(__file__).resolve().parent
t=q.parents[2];base=t/'cl788_wayformer_ledger_stage_b/records'
def sha(b):return hashlib.sha256(b).hexdigest()
def check(n,x,y):
 print(n,'expected',y,'observed',x)
 if x!=y:raise ValueError(n)
rule=t/'cl1168_ruling_wf_nuplan_243_gate_stays_and_142_estimate_inputs/RULING_CL1168_WF_NUPLAN_243_GATE_STAYS_AND_142_ESTIMATE_INPUTS.md'
check('rule',sha(rule.read_bytes()),'2e3cbebdff21e88671e21eefc3bc7f8bb8f7a0b0ee49f5fc48056539b80f3e86')
receipt=rule.with_name('CLAIMS_'+rule.stem+'.txt').read_text('utf8').splitlines()
check('receipt',receipt[-1],'RESULT: PASS');check('binding',receipt[1].split()[-1],sha(rule.read_bytes()))
for l in rule.read_text('utf8').splitlines():
 if not re.match(r'^C\d+ \| (line|sha) \| ',l):continue
 n,k,path,*v=l.split(' | ')
 if n in ['C12','C13']:
  print(n,'context only; no access to other tasks');continue
 p=t/path[3:]
 if k=='sha':check(n,sha(p.read_bytes()),v[0])
 else:check(n,v[1][10:-1] in p.read_text('utf8').splitlines()[int(v[0])-1],True)
def take(n):
 b=(base/n).read_bytes()
 print('source',n,sha(b))
 return b.decode('utf8')
a=json.loads(take('s20261006_formal_first_readback/formal_gpu.json'))
b=json.loads(take('S07_FORMAL_AVAILABLE_BINDINGS_20261205.json'))['formal_step']['gpu']
c,=[json.loads(x.split(' ',1)[1])['records']['formal.step.json']['gpu'] for x in take('S08_STATUS_20261205_03_RAW.txt').splitlines() if x.startswith('CL788_S08_SEGMENTED_PROGRESS ')]
print('hardware 142 from launch records')
for n in ('FULL02_DEPLOY_AND_LAUNCH_06_RAW.txt','S07_DEPLOY_LAUNCH_20261205_01_RAW.txt','S08_SEGMENTED_DEPLOY_LAUNCH_20261205_01_RAW.txt'):
 data=take(n)
 print(sorted(set(re.findall(r'GPU 0: NVIDIA [\w.-]+|MIG 7g\.40gb[^\r\n]{0,85}',data))))
print('driver candidates in deployment, status and GPU records')
hits=[]
for p in sorted(base.iterdir()):
 if not re.fullmatch(r'(?:FULL02|S07|S08).*(?:DEPLOY|STATUS|PREFLIGHT|GPU|SEQUENCE_ENV|PROGRESS|LAUNCH|FORMAL_WAIT).*RAW\.txt',p.name) or re.search('GATE|CODEX|FIXTURE|TEST|PACKING',p.name) or p.is_symlink():continue
 data=p.read_bytes()
 tags=sorted(set(x.decode() for x in re.findall(rb'(?i)(?:driver[ _]version|nvidia-smi|nvidia_driver|driver)[":,= \t]+[0-9]{3}\.[0-9.]+',data)))
 print('hardware field search',p.name,sha(data),tags)
 if tags:hits.append(p.name)
print('142 driver',hits or 'unknown')
print('243 hardware',next(l for l in (t/'cl131_post_seed2_tools/phase_b/ssh_log/7669_10.4.42.243/stdout.txt').read_text().splitlines() if l.startswith('NVIDIA ')))
# Candidate names only. Never open a protected subtree or a payload.
headers=[]
for path,dirs,names in os.walk(t/'wayformer_posttraining_ports'):
 dirs[:]=[x for x in dirs if not re.search(r'(?i)label|truth|seal|protected|score|^\.|prediction|synthetic|__pycache__',x) and not (Path(path)/x).is_symlink()]
 for name in names:
  if not re.fullmatch(r'(?i)(?:.*[_-])?(?:index|header)(?:[_-].*)?\.json',name):continue
  p=Path(path)/name
  if re.search('(?i)label|truth|seal|protected|score',name):continue
  if re.search('(?i)cache|held.?out|hold.?out',str(p)):headers.append(str(p.relative_to(t)))
print('candidate cache headers/indices by name',headers)
n=int(re.search(r'记录是 ([\d,]+) 窗',rule.read_text('utf8'))[1].replace(',',''))
w=int(re.search('full ([0-9]+)',(q/'records/subset41.txt').read_text())[1])
check('CL1168 proxy',n,4817);check('dev',w,2915)
wall=fw=0
for i,x in enumerate((a,b,c),6):
 print('seed',i,'gpu',x.get('cuda_visible',x.get('card')),'forward seconds',x['forward_seconds'],'wall seconds',x['wall_seconds'])
 check('timed actions',x['actions'],2563170)
 print('estimated hours by window',x['wall_seconds']*n/w/3600)
 wall+=x['wall_seconds'];fw+=x['forward_seconds']
print('three seeds elapsed seconds',wall,'forward seconds',fw,'scale',n/w,'estimated sequential wall hours',wall*n/w/3600,'forward hours',fw*n/w/3600)
print('06 only extrapolated all three hours',3*a['wall_seconds']*n/w/3600)
print('all three at slowest 08 rate hours',3*c['wall_seconds']*n/w/3600)
