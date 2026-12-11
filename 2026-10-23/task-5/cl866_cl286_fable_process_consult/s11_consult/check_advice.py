"""Check advisory factual premises from saved evidence and an inert native-function replay."""
from pathlib import Path
import ast,base64,hashlib,io,json,tarfile,types
R=Path(__file__).resolve().parent;T=R.parents[1];P=T/'cl286_noise_controls_execution';S=P/'c849/s9_ack_contract_01';B=P/'c849/s7_f4_01'
sha=lambda b:hashlib.sha256(b).hexdigest();checks=[]
def check(n,a,e):checks.append(dict(name=n,observed=a,expected=e,match=a==e))
resp=json.loads((R/'api_02_network/RESPONSE.raw.json').read_bytes());check('returned model',resp['model'],'claude-fable-5-2');check('completed',resp['stop_reason'],'end_turn')
before=json.loads((S/'future_ssh_records/F4main.before.json').read_bytes());check('driver identity is local orchestrator',before['driver_sha256'],sha((S/'native_driver.py').read_bytes()))
records=[json.loads(x[len('P14_PREPARED '):]) for x in (B/'ssh_records_retry_01/03_prepare_once.stdout.txt').read_text(encoding='utf8').splitlines() if x.startswith('P14_PREPARED ')]
info=next(x for x in records if x['case']=='F4main');archive=base64.b64decode(info['archive_base64']);check('archive hash',sha(archive),info['archive_sha256'])
with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
 files={m.name:tar.extractfile(m).read() for m in tar.getmembers() if m.isfile()}
manifest=json.loads((B/'payload/PAYLOAD_MANIFEST.json').read_bytes())
for name in ('f4_main_driver.py','f4_main_auth.py','check_main.py'):
 check('bundle helper '+name,manifest[name],sha((B/'payload'/name).read_bytes()))
cfg=json.loads(files['amendment04/config.json']);check('DATA within original main case',cfg['paths']['data'].startswith(info['root']+'/'),True)
# Native run_role control flow: no production execution and no writes. Authentication and persistence are inert event stubs.
source=P/'amendment04_revision12_candidate/amendment04/cl286_truth.py';tree=ast.parse(source.read_bytes());fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='run_role');events=[]
def auth(*args):events.append('authenticated returned');return cfg,{},{}
def factory(*args):events.append('factory raised');raise RuntimeError('planned inert failure')
def persist(*args,**kwargs):events.append('persist_role_result reached');return 'digest'
def record(*args,**kwargs):events.append('atomic_record reached')
pipe=types.SimpleNamespace(send=lambda x:events.append('pipe send'),close=lambda:events.append('pipe close'))
ns=dict(now=lambda:'inert',authenticated=auth,persist_role_result=persist,atomic_record=record,Path=Path)
exec(compile(ast.Module(body=[fn],type_ignores=[]),str(source),'exec'),ns)
ns['run_role'](pipe,('f','fs','b','bs'),factory,'A1','seed',None,Path('unused'))
check('exception cleanup reaches persistence',events,['authenticated returned','factory raised','persist_role_result reached','atomic_record reached','pipe send','pipe close'])
out=dict(checks=checks,passed=all(x['match'] for x in checks),config_paths=cfg['paths'],main_root=info['root'],source_sha=sha(source.read_bytes()),limitations='Prepared helper identities and launch-bound bundle approval, not a post-stop live survey; inert replay proves control flow, not actual artifact creation.')
with (R/'ADVICE_CHECKS.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps(out))
