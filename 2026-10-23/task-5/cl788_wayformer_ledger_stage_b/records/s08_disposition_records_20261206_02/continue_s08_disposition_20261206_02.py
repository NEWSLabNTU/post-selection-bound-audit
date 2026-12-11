"""Apply the owner's recorded 08 packing disposition: access_check, adjudication receipt and DELIVERY for seed 20261008.

Derived from continue_s07_disposition_s08_certificate_20261206_01.py (72422a07, its adjudicate at line 66) for
dispatch aa4a2da6 Part B. Differences from the 07 controller:
  - seed 20261008 only; no launch08 / work08 (no certificate submission, no GPU, no child process);
  - takes the owner's recorded comparison (include or exclude) from the bound owner record and the configuration,
    which must agree; the 07 controller accepted include only (its line 78);
  - cause_resolved is taken from the bound investigation and must equal the owner record's value (07 required False);
  - the 08 SERIAL_AUDIT is bound by digest in the configuration and must be all_identical for seed 20261008;
  - refuses when 08 access_check.json or DELIVERY.json already exists;
  - the stopped 08 records named in preserved_stops are checked at start and again after the writes;
  - writes into a new continuation root (continuation_20261206_02); 'verify' re-checks the result read-only.
It does not edit the r6/r7 sources, the stopped terminals, the ledgers, DIFFERENCES or RECEIPT.
Writes on 142 (adjudicate only): seed_20261008/certificate_r7_a01/access_check.json,
continuation_20261206_02/S08_ADJUDICATION.json, seed_20261008/DELIVERY.json (all with mode "x").
"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys

ROOT=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
HERE=ROOT/'continuation_20261206_02'
PYTHON='/home/thsxw/cl464/venv310/bin/python'
EIGHT=ROOT/'seed_20261008'
SEED=20261008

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
    if cfg.get('schema')!='cl788-s08-disposition-continuation-v1' or cfg.get('seed')!=SEED:
        raise ValueError('continuation schema or seed differs')
    if digest(__file__)!=cfg['controller_sha256']:raise ValueError('continuation source differs')
    if cfg['comparison'] not in ('include','exclude'):raise ValueError('configuration comparison is not include or exclude')
    for ref in cfg['original_files'].values():
        if digest(ref['path'])!=ref['sha256']:raise ValueError('original caller differs: '+ref['path'])
    for ref in cfg['payloads'].values():
        if digest(ref['path'])!=ref['sha256']:raise ValueError('authority/evidence payload differs: '+ref['path'])
    sys.path[:0]=[str(ROOT),str(ROOT/'bundle')]
    import coordinate_full02 as original
    base=original.base
    source=base.ensure_source()
    binding=base.read(source[2]['path'])
    required=binding['launch'][str(SEED)]['required_process_env']
    sys.path[:0]=[str(ROOT/'bundle/cl131_post_seed2_tools/tools'),*required['PYTHONPATH'].split(os.pathsep)]
    base.install_imports()
    from run_stage_b_r6 import verify_bundle
    verify_bundle(base.BUNDLE,source[0]['path'],base.MANIFEST_SHA)
    base.bind(ROOT/'bundle_r7/SHA256SUMS_CL788_CODE_r7.txt',original.R7_SHA)
    for ref in cfg['preserved_stops'].values():check(ref)
    return cfg,original,base

def verify_delivery(cfg,base):
    a=EIGHT/'certificate_r7_a01/access_check.json'
    result=base.read(a)
    if result!=dict(status='settled',comparison=cfg['comparison'],decision_sha256=cfg['payloads']['decision']['sha256'],
                    packing_sha256=cfg['packing_sha256']):raise ValueError('08 disposition differs')
    terminal=base.read(HERE/'S08_ADJUDICATION.json')
    if terminal['status']!='completed' or terminal['access_check']!=base.bind(a):raise ValueError('08 adjudication receipt differs')
    delivery=base.read(EIGHT/'DELIVERY.json')
    if (delivery['seed']!=SEED or delivery['card']!=base.MIG or delivery['method']!='r7_parallel'
            or delivery['artefacts']['access_check']!=base.bind(a)):
        raise ValueError('08 final delivery differs')
    for ref in cfg['preserved_stops'].values():check(ref)
    return base.bind(a)

def adjudicate(cfg,original,base):
    from packing_gate import access_gate
    attempt=EIGHT/'certificate_r7_a01'
    decision=cfg['payloads']['decision']
    for p,expected in ((EIGHT/'formal/INDEX.json',cfg['formal08_sha256']),
                       (attempt/'ledger/INDEX.json',cfg['certificate08_sha256'])):base.bind(p,expected)
    if Path(cfg['serial_audit08']['path'])!=attempt/'SERIAL_AUDIT.json':raise ValueError('08 serial audit path differs')
    audit=check(cfg['serial_audit08'])
    if audit['all_identical'] is not True or audit['seed']!=SEED:raise ValueError('08 serial audit does not pass')
    owner=base.read(cfg['payloads']['owner']['path'])
    investigation=base.read(cfg['payloads']['investigation']['path'])
    if owner['seed']!=SEED or owner['comparison']!=cfg['comparison']:
        raise ValueError('configuration does not carry the owner recorded comparison')
    if investigation['seed']!=SEED or investigation['cause_resolved']!=owner['cause_resolved']:
        raise ValueError('owner record and investigation differ on seed or cause_resolved')
    if (attempt/'access_check.json').exists() or (EIGHT/'DELIVERY.json').exists():
        raise ValueError('08 access_check or DELIVERY already exists: reconcile instead of writing again')
    result=access_gate(attempt/'compare/RECEIPT.json',cfg['packing_sha256'],
                       cfg['formal08_sha256'],cfg['certificate08_sha256'],decision)
    if (result['status'],result['comparison'])!=('settled',cfg['comparison']):
        raise ValueError('owner disposition was not settled as recorded')
    access=base.write(attempt/'access_check.json',result)
    status=dict(status='completed',seed=SEED,operation='owner_disposition_after_preserved_investigation_stop',
        time=base.now(),access_check=access,comparison=result['comparison'],owner=cfg['payloads']['owner'],
        investigation=cfg['payloads']['investigation'],decision=decision,cause_resolved=investigation['cause_resolved'],
        serial_audit=cfg['serial_audit08'],preserved_stops=cfg['preserved_stops'],
        controller=base.bind(__file__),configuration=base.bind(HERE/'continuation.json'))
    receipt=base.write(HERE/'S08_ADJUDICATION.json',status)
    delivery=original.delivery(EIGHT,SEED,attempt/'ledger',attempt,status,'r7_parallel')
    verify_delivery(cfg,base)
    base.event('S08_OWNER_DISPOSITION_SETTLED',dict(result=result,access_check=access,adjudication=receipt,delivery=delivery))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=('adjudicate','verify'))
    p.add_argument('--configuration-sha',required=True)
    a=p.parse_args();cfg,original,base=load(a.configuration_sha)
    if a.mode=='adjudicate':adjudicate(cfg,original,base);return 0
    base.event('S08_OWNER_DISPOSITION_VERIFIED',dict(access_check=verify_delivery(cfg,base)))
    return 0
if __name__=='__main__':sys.exit(main())
