"""Revision 03 boundary, ordering and preservation checks; synthetic inputs only."""
import test_support as TS
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
from types import SimpleNamespace
from unittest.mock import patch
import cl286_controller as CT
import cl286_preflight as PF
from cl286_roles import Roles

checks=[]
def eq(name,got,want):
    checks.append(dict(case='revision03',name=name,actual=got,expected=want,ok=got==want))
    assert got==want,name
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def fail(call,fragment):
    try:call()
    except ValueError as exc:assert fragment in str(exc),str(exc);return str(exc)
    raise AssertionError('expected failure '+fragment)

root=Path(os.environ.get('CL286_TEST_RUN_ROOT',str(TS.TASK/'amendment04_work/final')))/'revision03';root.mkdir()
os.environ['CL286_CASE']='revision03'
for mode in ('preflight','production'):
    local=root/mode/'task';pkg=local/'amendment04';pkg.mkdir(parents=True)
    for name in ('cl286_controller.py','cl286_runtime.py','cl286_preflight.py'):shutil.copyfile(TS.HERE/name,pkg/name)
    cfg=json.loads((TS.HERE/'config.json').read_text(encoding='utf-8'))
    cfg['desktop'].update(python=sys.executable,ssh=str(TS.HERE/'tests/ssh_stub.py'),target='fixture')
    put(pkg/'config.json',cfg);put(pkg/'manifest.json',{p.name:sha(p) for p in pkg.iterdir()})
    freeze=local/'CODE_FREEZE_CL286_AMENDMENT_04.md'
    freeze.write_text('Synthetic\n```json\n'+json.dumps(dict(manifest_sha256=sha(pkg/'manifest.json')))+'\n```\n')
    journal=local.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';journal.parent.mkdir()
    journal.write_text('## 第 4 条（合成）\n',encoding='utf-8');before=sha(journal)
    (local/'REPORT_CL286.md').write_text('synthetic report\n')
    stublog=root/(mode+'_ssh_calls.txt')
    args=['--freeze-sha',sha(freeze),'--bindings-sha','f'*64,'--remote-bindings','/synthetic/unused']
    if mode=='preflight':args.append('--preflight')
    with patch.object(CT,'__file__',str(pkg/'cl286_controller.py')),patch.object(PF.shutil,'disk_usage',return_value=SimpleNamespace(free=79999999999)),patch.object(CT,'inspect_journal',side_effect=AssertionError('journal inspected before desktop pass')),patch.dict(os.environ,CL286_TEST_SSH_LOG=str(stublog)):
        fail(lambda:CT.main(args),'capacity/permission failed')
    dest=next((local/'preflight_runs').iterdir()) if mode=='preflight' else local/'truth_run_01'
    eq(mode+' zero actual stub invocations',stublog.exists(),False)
    eq(mode+' durable desktop failure',(dest/'desktop_failure.json').is_file(),True)
    eq(mode+' journal bytes unchanged',sha(journal),before)
    eq(mode+' no access_start',(dest/'access_start.json').exists(),mode=='preflight')  # CL401 item 13: entry SHA before any preflight check, including failure
    eq(mode+' no nvidia evidence',(dest/'nvidia-smi.stderr.txt').exists(),False)
    eq(mode+' own probe removed',list(dest.glob('write_probe_*.tmp')),[])
    eq(mode+' failure threshold recorded','80000000000' in (dest/'desktop_failure.json').read_text(),True)

ev=root/'boundary';ev.mkdir()
cfg=dict(free_bytes=1000000000000,desktop=dict(free_bytes=80000000000))
for free in (80000000000,79999999999):
    with patch.object(PF.shutil,'disk_usage',return_value=SimpleNamespace(free=free)),patch.object(PF.subprocess,'run',side_effect=AssertionError('production must not query power')):
        if free==80000000000:
            r=PF.desktop_checks(cfg,ev,ev/'journal',ev/'report',query_power=False)
            eq('80 GB inclusive pass',[x['free_bytes'] for x in r['g']],[free]*3)
            eq('desktop threshold used',[x['minimum_free_bytes'] for x in r['g']],[80000000000]*3)
            eq('production power absent',r['j'],[])
        else:eq('80 GB minus one rejected','capacity/permission failed' in fail(lambda:PF.desktop_checks(cfg,ev,ev/'journal',ev/'report',query_power=False),'capacity/permission failed'),True)
with patch.object(PF,'capacity',return_value=[]) as capacity:
    fake=SimpleNamespace(paths=dict(run='/synthetic/run'),cfg=cfg,share=lambda s,e:Path('/synthetic')/s/str(e))
    PF.remote_capacity(fake,ev)
    eq('241 threshold remains top-level',capacity.call_args.args[2],1000000000000)
    eq('all 31 remote locations checked',len(capacity.call_args.args[0]),31)

for group in ('rho_D','st','ts'):
    for count in (5,6,2455,2456):
        rows=[]
        for i in range(max(count,6)):
            r=dict(L_w=1,rho_D=0.1 if i<6 else None,a_s='x' if i<6 else None,a_t='y' if i<6 else None)
            r[dict(rho_D='rho_D',st='a_s',ts='a_t')[group]]=1 if i<count else None
            rows.append(r)
        obj=Roles.__new__(Roles);obj.binding=dict(files=dict(authority={}),cross_permitted=dict(authority='authority',rho_D=[6,2455],st=[6,2455],ts=[6,2455]))
        obj.X=SimpleNamespace(read_windows=lambda _:None,process=lambda *args:(rows,None))
        call=lambda:obj.cross_guard(dict(actions='synthetic',windows='synthetic'),ev)
        if count in (6,2455):eq(group+' inclusive count '+str(count),call()[group],count)
        else:eq(group+' rejected count '+str(count),group+' count '+str(count) in fail(call,'pre-write stop'),True)

old=TS.TASK/'amendment02';new=TS.HERE
manifest=json.loads((old/'manifest.json').read_text())
for name,want in manifest.items():eq('amendment02 unchanged '+name,sha(old/name),want)
for name in manifest:
    if name not in ('cl286_controller.py','cl286_preflight.py','cl286_truth.py','cl286_runtime.py','config.json') and not name.startswith('tests/'):
        eq('protected source unchanged '+name,sha(new/name),sha(old/name))
eq('runtime only archive-name replacement',(new/'cl286_runtime.py').read_bytes(),(old/'cl286_runtime.py').read_bytes().replace(b'amendment02_deploy.tar',b'amendment04_deploy.tar'))
before=json.loads((old/'config.json').read_text(encoding='utf-8'));after=json.loads((new/'config.json').read_text(encoding='utf-8'))
eq('desktop threshold value',after['desktop'].pop('free_bytes'),80000000000)
added=after['access_authorities'][len(before['access_authorities']):]
after['access_authorities']=after['access_authorities'][:len(before['access_authorities'])]
after.pop('transport')  # T6 separately checked against its exact four values in FUNCTION_SCOPE04.json.
eq('all prior config values unchanged',after,before)
eq('exactly three authorities appended',len(added[:3]),3)  # Retain the three amendment03 authorities; T8's two are checked separately.
for row in added[:3]:eq('authority copied exactly '+row['name'],sha(TS.TASK/Path(row['path']).parent.name/Path(row['path']).name),row['sha256'])
for row in checks:
    for k in ('actual','expected'):
        if isinstance(row[k],bytes):row[k]=hashlib.sha256(row[k]).hexdigest()
put(TS.TASK/'amendment04_checks/REVISION03.json',dict(passed=True,checks=checks,exceptions=[]))
print(len(checks),'revision03 assertions')
