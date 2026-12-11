"""Check saved remote observations; does not connect or load checkpoints."""
from pathlib import Path
from hashlib import sha256
import json
H=Path(__file__).resolve().parent
ROOT=H.parents[2]
def records(name,tag):
 return [json.loads(l[len(tag)+1:]) for l in (H/name).read_text(encoding='utf-8-sig').splitlines() if l.startswith(tag+' ')]
initial=records('TERMINAL_02_RAW.txt','FILE')[0]
daemon=json.loads(initial['text'])
details=records('TERMINAL_DETAILS_01_RAW.txt','FILE')
docs={r['path']:json.loads(r['text']) for r in details}
for r in details:
 assert sha256(r['text'].encode()).hexdigest()==r['sha256']
out=[]
for seed in (20261006,20261007,20261008):
 name=f'formal-s{seed}-v1'; d=daemon['runs'][name]; launch=daemon['launch_records'][name]
 lin=next(r for r in records('TERMINAL_02_RAW.txt','LINEAGE') if '/'+name+'/' in r['path'])
 start,last=lin['first'],lin['last']; rid=last['run_id']
 p=f'/tmp3/thsxw_wf/train/{name}/runs/{rid}'
 run,end=docs[p+'/run_record.json'],docs[p+'/run_end_record.json']
 config=docs[launch['config']]; fields={k:v['value'] for k,v in config['fields'].items()}
 assert d['state']==end['terminal_state']=='finished'
 assert d['result']['exit_code']==0 and d['result']['completed_epochs']==end['completed_epochs']==150
 assert end['run_identity']==run['run_identity']==name and run['seed']==seed
 assert end['run_id']==rid and end['controlled_stop'] is None
 assert end['saved_epochs']==list(range(1,151))
 assert next(r for r in records('TERMINAL_DETAILS_01_RAW.txt','EPOCHS') if r['run']==name)['epochs']==list(range(1,151))
 assert end['last_complete_checkpoint']['checkpoint_sha256']==last['checkpoint_sha256']
 ck=next(r for r in records('TERMINAL_DETAILS_01_RAW.txt','CHECKPOINT') if '/'+name+'/' in r['path'])
 assert ck['match'] and ck['observed']==last['checkpoint_sha256']
 cfgsha=next(r['sha256'] for r in details if r['path']==launch['config'])
 assert cfgsha==launch['config_sha256']==d['config_sha256']==run['config_file_sha256']==run['launch_record']['config_sha256']
 assert run['binding_config_sha256']==start['binding_config_sha256']
 assert run['values']['entry_code_sha256']==fields['entry_code_sha256']
 assert run['launch_record']['launcher_sha256']==fields['entry_code_sha256']['entry_launcher.py']
 code=[]
 for file,expected in fields['entry_code_sha256'].items():
  local=ROOT/'cl471_wayformer_training/entry_v2'/file
  got=sha256(local.read_bytes()).hexdigest()
  assert got==expected,(file,expected,got)
  code.append(dict(path=str(local),sha256=got))
 assert next(r for r in records('TERMINAL_02_RAW.txt','PROCESS') if r['run']==name)['cmdline'] is None
 out.append(dict(seed=seed,run=name,run_id=rid,ended=d['ended'],epochs=150,exit_code=0,
                 checkpoint=ck,config_sha256=cfgsha,entry_files_matched=len(code),entry_code=code,
                 launch_record=run['launch_record'],run_end_record=end))
print(json.dumps(dict(status='PASS',scope='Three training terminal records and config-to-launch-to-local-entry identity. Does not approve downstream access or re-audit original release.',runs=out),indent=2))
