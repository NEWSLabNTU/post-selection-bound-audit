"""In-process entry for a separately authenticated, isolated supervisor. No auto issuer or dynamic import."""
from dataclasses import dataclass
import json
import socket
import sys
import numpy as np
from origin_ready import (Stop, need, digest, canon, is_sha, references, basis, ENGINE, PLAN, ORDER,
                          DECISION, SEEDS, POLICY, ARM, RUNTIME_TABLE)
from projection_ready import project
from reader_ready import DevelopmentCursor

def candidate(seed,*,original_code,review_bytes):
    """Inert preflight request. The independent desk must never issue from this object alone."""
    need(type(seed) is int and seed in SEEDS,'system')
    catalog=references(original_code,review_bytes)
    return dict(purpose='REQUEST_ONLY',arm=ARM,order=ORDER,decision=DECISION,seed=seed,plan=PLAN,
                prerequisites=list(SEEDS[:SEEDS.index(seed)]),basis=basis(seed,catalog[seed]),
                engine=ENGINE,identity_table=RUNTIME_TABLE,projection_rule=POLICY,
                windows=2915,days=40,whole_store_passes=1,opens=1,
                issue=None,authorization=None,reservation=None,binding_sha256=None,site_release=None)

@dataclass(frozen=True)
class Prepared:
    engine: object
    seed: int
    expected_sha256: str
    binding_bytes: bytes
    rows: tuple
    source: DevelopmentCursor
    check: object

def _prepare(*,engine,seed,expected_sha256,binding_bytes,src,port,profile):
    need(seed in SEEDS and type(seed) is int and type(binding_bytes) is bytes and
         digest(binding_bytes)==expected_sha256,'independent binding')
    b=json.loads(binding_bytes)
    need(canon(b)==binding_bytes and set(b)=={'arm','profile','seed','common','system','windows','days'}
         and b['arm']==ARM and b['profile']==profile and type(b['seed']) is int and b['seed']==seed,'scope')
    cm=b['common']
    sy=b['system']
    need(set(cm)==set(engine.COMMON) and set(sy)==set(engine.PER_SEED) and
         all(is_sha(x) for x in (*cm.values(),*sy.values())),'binding fields')
    need(cm['program']==ENGINE and cm['scope']==ORDER and cm['registration']==PLAN,'scope pins')
    need(all(cm[k]==h for k,h in src['shared']['common'].items()) and
         all(sy[k]==h for k,h in src['system'].items()),'origin pins')
    need(sy['authorization']!=sy['reservation'] and src['historical_index'] not in
         (sy['authorization'],sy['reservation'],expected_sha256),'old issue')
    if profile=='BOUND_DEV':
        need((b['windows'],b['days'])==(2915,40),'dev size')
    envelope=canon(dict(arm=ARM,owner=DECISION,order=ORDER,registration=PLAN,seed=seed,profile=profile,
                        binding_sha256=expected_sha256,basis=basis(seed,src),program=ENGINE,
                        runtime=cm['runtime'],reservation=sy['reservation'],authorization=sy['authorization'],
                        prior=list(SEEDS[:SEEDS.index(seed)]),projection_rule=POLICY))
    def check(phase):
        # Only the independent custodian may authenticate this envelope against its own anchors.
        need(port.confirm(phase,envelope) is True,'administrative '+phase)
    check('RESERVED_BEFORE_INPUTS')
    rows=project(engine,src,port)
    d=engine.project(rows)
    engine._validate_binding(binding_bytes,seed,d,dict(profile=profile,program=ENGINE,runtime=cm['runtime']))
    check('PROJECTION_VERIFIED')
    source=DevelopmentCursor(seed,expected_sha256,d['keys'],src['shared']['common'],port,check)
    return Prepared(engine,seed,expected_sha256,binding_bytes,rows,source,check)

def prepare(*,engine,seed,expected_sha256,binding_bytes,original_code,review_bytes,port):
    """Production candidate. Caller must restrict execution to its pinned modules, ports and current issue."""
    need(type(seed) is int and seed in SEEDS,'system')
    need(socket.gethostname()=='newslab-server-241' and sys.flags.isolated and sys.flags.dont_write_bytecode
         and not sys.flags.optimize and np.__version__=='2.2.6','station')
    src=references(original_code,review_bytes)[seed]
    return _prepare(engine=engine,seed=seed,expected_sha256=expected_sha256,binding_bytes=binding_bytes,
                    src=src,port=port,profile='BOUND_DEV')

def run_one(*,cohort,prepared,put_and_readback):
    """No next-seed progression here. An independent supervisor verifies true process exit."""
    p=prepared
    cur=p.source
    try:
        need(type(cohort) is p.engine.Cohort and not cur.invalid and not cur.opened and
             not cur.closed and not cur.finished,'one attempt')
        need(cohort.pins['profile']==json.loads(p.binding_bytes)['profile'],'profile')
        p.check('START')
        def sink(data):
            need(cur.closed and cur.finished and not cur.invalid and cur.lookups==len(p.rows),'before write')
            p.check('BEFORE_PRIVATE_WRITE')
            return put_and_readback(data)
        receipt=cohort.fit_one(p.seed,expected_sha256=p.expected_sha256,binding_bytes=p.binding_bytes,
                               rows=p.rows,source=cur,put_and_readback=sink)
        need(cur.closed and cur.finished and receipt['windows']==cur.lookups and
             receipt['binding_sha256']==p.expected_sha256,'exit coverage')
        p.check('RETURN')
        return receipt
    except BaseException:
        cur.abort()
        raise

def launch_one(*,cohort,put_and_readback,**args):
    return run_one(cohort=cohort,prepared=prepare(**args),put_and_readback=put_and_readback)

if __name__=='__main__':
    raise SystemExit('No standalone authority. Use the separately reviewed supervisor entry.')
