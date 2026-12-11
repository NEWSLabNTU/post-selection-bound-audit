import os,socket,json,hashlib,subprocess,shutil,time
from pathlib import Path
assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
N=Path('/root/autodl-tmp/autobot_train_v1');P=Path('/root/autodl-tmp/autobot_prep_v1');D=Path('/root/autodl-tmp/autobot_data_check_v1')
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
def cmd(args):return subprocess.run(args,text=True,capture_output=True,check=True).stdout
(N/'logs/pids.jsonl').open('a').write(json.dumps(dict(name='preflight',pid=os.getpid(),time=time.time()))+'\n')
r={'source_report_sha256':sha(D/'report.md'),'asserted_report_contains_only_pending_5c':'唯一未满足的本轮放行条件是第5c条' in (D/'report.md').read_text()}
if (N/'A1/result.json').exists():shutil.copy2(N/'A1/result.json',N/'A1/result_before_command_alignment.json');shutil.copy2(N/'A1/pip_freeze_actual.txt',N/'A1/pip_freeze_default_attempt.txt')
frozen={}
for line in (P/'smoke_v2/frozen_code_sha256.txt').read_text().splitlines():
 if line.strip():h,k=line.split(None,1);frozen[k]=h
rows=[]
for p in sorted((P/'impl_v2').iterdir()):
 if p.is_file():
  key='impl_v2/'+p.name;got=sha(p);rows.append(dict(file=str(p),expected=frozen.get(key),sha256=got,equal=got==frozen.get(key)))
r['code']=rows
m=json.loads((D/'item7/CACHE_MANIFEST.json').read_text());print('MANIFEST_SHAPE',type(m).__name__,list(m)[:5] if isinstance(m,dict) else 'list',flush=True)
entries=m['files'] if isinstance(m,dict) else m
c=[]
for row in entries:
 p=Path(row['path']);p=p if p.is_absolute() else Path('/root/autodl-tmp/autobot_prepare_v1')/p;s=p.stat();got=sha(p);size=row.get('bytes',row.get('size'));c.append(dict(path=str(p),bytes=s.st_size,mtime_ns=s.st_mtime_ns,sha256=got,equal=got==row['sha256'] and s.st_size==size))
r['cache']=c;r['cache_count']=len(c)
actual=cmd(['/root/miniconda3/envs/autobot_v1/bin/python','-B','-m','pip','freeze','--all']);expected=(P/'item1/env48329/pip_freeze.txt').read_text()
(N/'A1/pip_freeze_actual.txt').write_text(actual);r['pip_equal']=actual.splitlines()==expected.splitlines();r['pip_expected_sha256']=sha(P/'item1/env48329/pip_freeze.txt')
repos={'UniTraj':'dea7c7447bb5ea68d907ef7e6f50cbcad80e7476','ScenarioNet':'d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170','nuplan-devkit':'e9241677997dd86bfc0bcd44817ab04fe631405b'};rr=[]
for name,h in repos.items():
 root=Path('/root/autodl-tmp/autobot_cert_v1/repos')/('scenarionet' if name=='ScenarioNet' else name);head=cmd(['git','--no-optional-locks','-C',str(root),'rev-parse','HEAD']).strip();status=cmd(['git','--no-optional-locks','-C',str(root),'status','--porcelain'])
 rr.append(dict(repo=name,HEAD=head,expected=h,status=status,equal=head==h and not status))
r['repos']=rr
gpu=subprocess.run(['nvidia-smi'],text=True,capture_output=True);(N/'A1/nvidia_smi.txt').write_text(gpu.stdout+gpu.stderr);r['nvidia_smi_rc']=gpu.returncode
df=cmd(['df','-B1','/root/autodl-tmp']);(N/'A1/df.txt').write_text(df);r['disk_free']=shutil.disk_usage(N).free
r['passed']=r['asserted_report_contains_only_pending_5c'] and all(x['equal'] for x in rows) and len(c)==70 and all(x['equal'] for x in c) and r['pip_equal'] and all(x['equal'] for x in rr)
(N/'A1/result.json').write_text(json.dumps(r,indent=1));print('A1',r['passed'],'code',len(rows),'cache',len(c),'pip',r['pip_equal'],'repos',rr,'disk_free',r['disk_free'],flush=True)
if not r['passed']:raise SystemExit(2)
shutil.copy2(D/'item7/formal_data_spec_v2.json',N/'formal_spec.json')
for src,dst in [(D/'source/mini_split.csv',N/'source/mini_split.csv'),(D/'report.md',N/'source/data_check_report.md'),(D/'source/cache_config.yaml',N/'source/cache_config.yaml')]:shutil.copy2(src,dst)
text=(N/'PROMPT.txt').read_text();decision=text[text.index('七、人工决定'):];(N/'HUMAN_DECISIONS.md').write_text(decision)
register=(N/'source/REGISTER_AS_RECEIVED.md').read_text();assert '### 10.4' in register and 'location' in register
gate=dict(data_check_six_conditions='满足放行条件',basis='A1 unchanged evidence plus registered 10.1/10.2 decisions; no training authorization',phase_B_authorized=False,formal_spec_source=str(D/'item7/formal_data_spec_v2.json'),formal_spec_sha256=sha(N/'formal_spec.json'),human_decisions_sha256=sha(N/'HUMAN_DECISIONS.md'),registered_city_rule_present=True)
(N/'release_recheck.json').write_text(json.dumps(gate,ensure_ascii=False,indent=1))
print('A2_A3_PASS',flush=True)
