"""Apply the owner's 07 disposition, then enter the original 08 certificate route.

This is a new orchestration revision. It does not edit the r6/r7 scientific
sources, old scope terminals, existing formal ledgers, or original differences.
"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import traceback

ROOT=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
HERE=ROOT/'continuation_20261206_01'
PYTHON='/home/thsxw/cl464/venv310/bin/python'
SEVEN=ROOT/'seed_20261007'
EIGHT=ROOT/'seed_20261008'

def read(p):return json.loads(Path(p).read_bytes())
def digest(p):
    h=sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()
def check(ref):
    if digest(ref['path'])!=ref['sha256']:raise ValueError('bound artifact differs: '+ref['path'])
    return read(ref['path'])

def load(wanted):
    if Path(__file__).resolve().parent!=HERE or Path(sys.executable).resolve()!=Path(PYTHON).resolve():
        raise ValueError('continuation location/interpreter differs')
    cfg=check(dict(path=str(HERE/'continuation.json'),sha256=wanted))
    if digest(__file__)!=cfg['controller_sha256']:raise ValueError('continuation source differs')
    for ref in cfg['original_files'].values():
        if digest(ref['path'])!=ref['sha256']:raise ValueError('original caller differs: '+ref['path'])
    for ref in cfg['payloads'].values():
        if digest(ref['path'])!=ref['sha256']:raise ValueError('authority/evidence payload differs: '+ref['path'])
    sys.path[:0]=[str(ROOT),str(ROOT/'bundle')]
    import coordinate_full02 as original
    base=original.base
    source=base.ensure_source()
    binding=base.read(source[2]['path'])
    required=binding['launch']['20261008']['required_process_env']
    sys.path[:0]=[str(ROOT/'bundle/cl131_post_seed2_tools/tools'),*required['PYTHONPATH'].split(os.pathsep)]
    base.install_imports()
    from run_stage_b_r6 import verify_bundle
    verify_bundle(base.BUNDLE,source[0]['path'],base.MANIFEST_SHA)
    base.bind(ROOT/'bundle_r7/SHA256SUMS_CL788_CODE_r7.txt',original.R7_SHA)
    for ref in cfg['preserved_stops'].values():check(ref)
    return cfg,original,base,binding

def verify_access(cfg,base):
    a=SEVEN/'certificate_r7_a01/access_check.json'
    result=base.read(a)
    if result!=dict(status='settled',comparison='include',decision_sha256=cfg['payloads']['decision']['sha256'],
                    packing_sha256=cfg['packing_sha256']):raise ValueError('07 disposition differs')
    terminal=base.read(HERE/'S07_ADJUDICATION.json')
    if terminal['status']!='completed' or terminal['access_check']!=base.bind(a):raise ValueError('07 adjudication receipt differs')
    delivery=base.read(SEVEN/'DELIVERY.json')
    if delivery['seed']!=20261007 or delivery['card']!=base.MIG or delivery['artefacts']['access_check']!=base.bind(a):
        raise ValueError('07 final delivery differs')
    return base.bind(a)

def adjudicate(cfg,original,base):
    from packing_gate import access_gate
    attempt=SEVEN/'certificate_r7_a01'
    decision=cfg['payloads']['decision']
    for p,expected in ((SEVEN/'formal/INDEX.json',cfg['formal07_sha256']),
                       (attempt/'ledger/INDEX.json',cfg['certificate07_sha256'])):base.bind(p,expected)
    audit=base.read(attempt/'SERIAL_AUDIT.json')
    if audit['all_identical'] is not True:raise ValueError('07 serial audit does not pass')
    if base.read(cfg['payloads']['investigation']['path'])['cause_resolved'] is not False:
        raise ValueError('owner retained unresolved numerical cause')
    result=access_gate(attempt/'compare/RECEIPT.json',cfg['packing_sha256'],
                       cfg['formal07_sha256'],cfg['certificate07_sha256'],decision)
    if (result['status'],result['comparison'])!=('settled','include'):raise ValueError('owner inclusion was not settled')
    access=base.write(attempt/'access_check.json',result)
    status=dict(status='completed',seed=20261007,operation='owner_disposition_after_preserved_investigation_stop',
        time=base.now(),access_check=access,owner=cfg['payloads']['owner'],investigation=cfg['payloads']['investigation'],
        decision=decision,cause_resolved=False,preserved_stops=cfg['preserved_stops'],
        controller=base.bind(__file__),configuration=base.bind(HERE/'continuation.json'))
    receipt=base.write(HERE/'S07_ADJUDICATION.json',status)
    delivery=original.delivery(SEVEN,20261007,attempt/'ledger',attempt,status,'r7_parallel')
    verify_access(cfg,base)
    base.event('S07_OWNER_DISPOSITION_SETTLED',dict(result=result,access_check=access,adjudication=receipt,delivery=delivery))

def verify_eight(cfg,base,binding):
    ready=base.read(EIGHT/'S08_FORMAL_READY.json')
    checkpoint=base.read(EIGHT/'final_checkpoint.json')
    actual=base.final_checkpoint(20261008,None)
    if actual!=checkpoint:raise ValueError('08 final checkpoint record changed')
    pair=base.read(EIGHT/'PAIR_INPUT_BINDINGS.json')['seeds']['20261008']
    if (actual['path'],actual['sha256'],binding['launch']['20261008']['sha256'])!=(
        pair['checkpoint_142']['path'],pair['checkpoint_142']['sha256'],pair['training_config_sha256']):
        raise ValueError('08 checkpoint/config input bindings differ')
    formal=base.ledger_ref(EIGHT,'formal',base.bind(EIGHT/'model_check.json'),checkpoint['sha256'])
    if formal!=ready['formal'] or formal['sha256']!=cfg['formal08_sha256']:
        raise ValueError('08 complete formal differs')
    return formal

def launch_eight(cfg,original,base,binding,wanted):
    access=verify_access(cfg,base)
    formal=verify_eight(cfg,base,binding)
    if any(EIGHT.glob('certificate_r7_a[0-9][0-9]')) or (EIGHT/'certificate').exists():
        raise ValueError('existing 08 certificate: reconcile instead of duplicate submission')
    if (HERE/'S08_CERTIFICATE_CONTINUATION.launch.json').exists():raise ValueError('continuation already launched')
    preflight=base.gpu_preflight(HERE,'s08_certificate_launch')
    required=binding['launch']['20261008']['required_process_env']
    env=dict(os.environ,CUDA_VISIBLE_DEVICES=base.MIG,CUDA_DEVICE_ORDER='PCI_BUS_ID',CUBLAS_WORKSPACE_CONFIG=':4096:8',
        PYTHONDONTWRITEBYTECODE='1',PYTHONBREAKPOINT='0',PYTHONHASHSEED=required['PYTHONHASHSEED'],
        PYTHONPATH=os.pathsep.join((str(ROOT/'bundle/cl131_post_seed2_tools/tools'),required['PYTHONPATH'])))
    command=[PYTHON,'-B',str(Path(__file__).resolve()),'work08','--configuration-sha',wanted]
    with (HERE/'S08_CERTIFICATE_CONTINUATION.stdout.txt').open('xb',buffering=0) as out,(HERE/'S08_CERTIFICATE_CONTINUATION.stderr.txt').open('xb',buffering=0) as err:
        child=subprocess.Popen(command,env=env,stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True)
    ticks=(Path('/proc')/str(child.pid)/'stat').read_text().split(') ',1)[1].split()[19]
    launch=dict(seed=20261008,pid=child.pid,pid_start_ticks=ticks,command=command,time=base.now(),
        controller=base.bind(__file__),configuration=base.bind(HERE/'continuation.json'),formal=formal,
        predecessor_access_check=access,card=base.MIG,preflight=preflight,previous_scope_stop=cfg['preserved_stops']['08'])
    receipt=base.write(HERE/'S08_CERTIFICATE_CONTINUATION.launch.json',launch)
    base.event('S08_CERTIFICATE_CONTINUATION_LAUNCHED',dict(receipt=receipt,launch=launch))

def work_eight(cfg,original,base,binding):
    result=dict(seed=20261008,pid=os.getpid(),controller=base.bind(__file__),configuration=base.bind(HERE/'continuation.json'))
    try:
        verify_access(cfg,base);verify_eight(cfg,base,binding)
        outputs=original.certificate_route(EIGHT,20261008)
        delivery=original.delivery(EIGHT,20261008,*outputs)
        result.update(status='completed',delivery=delivery)
    except Exception as exc:
        traceback.print_exc();result.update(status='stopped',reason=f'{type(exc).__name__}: {exc}')
    result['time']=base.now()
    base.write(HERE/'S08_CERTIFICATE_CONTINUATION.terminal.json',result)
    base.event('S08_CERTIFICATE_CONTINUATION_END',result)
    return 0 if result['status']=='completed' else 1

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=('adjudicate','launch08','work08'))
    p.add_argument('--configuration-sha',required=True)
    a=p.parse_args();cfg,original,base,binding=load(a.configuration_sha)
    if a.mode=='adjudicate':adjudicate(cfg,original,base);return 0
    if a.mode=='launch08':launch_eight(cfg,original,base,binding,a.configuration_sha);return 0
    return work_eight(cfg,original,base,binding)
if __name__=='__main__':sys.exit(main())
